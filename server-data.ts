export type CompanyRow = {
  id: string;
  owner_email: string;
  name: string;
  legal_name: string;
  tax_number: string;
  phone: string;
  email: string;
  address: string;
  city: string;
  country: string;
  currency: string;
  brand_color: string;
  logo_key: string | null;
  invoice_prefix: string;
  next_invoice_number: number;
  created_at: string;
};

export async function getDatabase() {
  const { env } = await import("cloudflare:workers");
  if (!env.DB) {
    throw new Error("La base D1 n’est pas disponible. Vérifiez la liaison DB.");
  }
  return env.DB;
}

export async function getBucket() {
  const { env } = await import("cloudflare:workers");
  if (!env.BUCKET) {
    throw new Error("Le stockage R2 n’est pas disponible. Vérifiez la liaison BUCKET.");
  }
  return env.BUCKET;
}

export function getOwnerEmail(request: Request) {
  return request.headers.get("oai-authenticated-user-email")?.trim().toLowerCase() || "demo@mafacture.app";
}

export function jsonError(error: unknown, status = 500) {
  const message = error instanceof Error ? error.message : "Une erreur inattendue est survenue.";
  return Response.json({ error: message }, { status });
}

export async function ensureSchema() {
  const db = await getDatabase();
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS companies (
      id TEXT PRIMARY KEY,
      owner_email TEXT NOT NULL UNIQUE,
      name TEXT NOT NULL,
      legal_name TEXT NOT NULL,
      tax_number TEXT NOT NULL,
      phone TEXT NOT NULL,
      email TEXT NOT NULL,
      address TEXT NOT NULL,
      city TEXT NOT NULL,
      country TEXT NOT NULL,
      currency TEXT NOT NULL DEFAULT 'XAF',
      brand_color TEXT NOT NULL DEFAULT '#4F46E5',
      logo_key TEXT,
      invoice_prefix TEXT NOT NULL DEFAULT 'FAC',
      next_invoice_number INTEGER NOT NULL DEFAULT 76,
      created_at TEXT NOT NULL
    )`),
    db.prepare("CREATE UNIQUE INDEX IF NOT EXISTS companies_owner_email_idx ON companies(owner_email)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS clients (
      id TEXT PRIMARY KEY,
      company_id TEXT NOT NULL,
      name TEXT NOT NULL,
      email TEXT NOT NULL,
      phone TEXT NOT NULL,
      address TEXT NOT NULL,
      tax_number TEXT NOT NULL,
      status TEXT NOT NULL DEFAULT 'active',
      created_at TEXT NOT NULL
    )`),
    db.prepare("CREATE INDEX IF NOT EXISTS clients_company_id_idx ON clients(company_id)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS products (
      id TEXT PRIMARY KEY,
      company_id TEXT NOT NULL,
      name TEXT NOT NULL,
      description TEXT NOT NULL,
      unit_price INTEGER NOT NULL,
      tax_rate REAL NOT NULL DEFAULT 19.25,
      unit TEXT NOT NULL DEFAULT 'forfait',
      active INTEGER NOT NULL DEFAULT 1,
      created_at TEXT NOT NULL
    )`),
    db.prepare("CREATE INDEX IF NOT EXISTS products_company_id_idx ON products(company_id)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS invoices (
      id TEXT PRIMARY KEY,
      company_id TEXT NOT NULL,
      client_id TEXT NOT NULL,
      number TEXT NOT NULL,
      issue_date TEXT NOT NULL,
      due_date TEXT NOT NULL,
      status TEXT NOT NULL DEFAULT 'draft',
      currency TEXT NOT NULL DEFAULT 'XAF',
      notes TEXT NOT NULL DEFAULT '',
      subtotal INTEGER NOT NULL,
      tax_total INTEGER NOT NULL,
      total INTEGER NOT NULL,
      created_at TEXT NOT NULL
    )`),
    db.prepare("CREATE INDEX IF NOT EXISTS invoices_company_id_idx ON invoices(company_id)"),
    db.prepare("CREATE INDEX IF NOT EXISTS invoices_client_id_idx ON invoices(client_id)"),
    db.prepare("CREATE UNIQUE INDEX IF NOT EXISTS invoices_company_number_idx ON invoices(company_id, number)"),
    db.prepare(`CREATE TABLE IF NOT EXISTS invoice_items (
      id TEXT PRIMARY KEY,
      invoice_id TEXT NOT NULL,
      product_id TEXT,
      description TEXT NOT NULL,
      quantity REAL NOT NULL,
      unit_price INTEGER NOT NULL,
      tax_rate REAL NOT NULL,
      line_subtotal INTEGER NOT NULL,
      line_tax INTEGER NOT NULL,
      line_total INTEGER NOT NULL
    )`),
    db.prepare("CREATE INDEX IF NOT EXISTS invoice_items_invoice_id_idx ON invoice_items(invoice_id)"),
  ]);
  return db;
}

function isoDate(offsetDays = 0) {
  const date = new Date();
  date.setUTCDate(date.getUTCDate() + offsetDays);
  return date.toISOString().slice(0, 10);
}

export async function ensureTenant(request: Request): Promise<CompanyRow> {
  const db = await ensureSchema();
  const ownerEmail = getOwnerEmail(request);
  const existing = await db.prepare("SELECT * FROM companies WHERE owner_email = ? LIMIT 1").bind(ownerEmail).first<CompanyRow>();
  if (existing) return existing;

  const now = new Date().toISOString();
  const companyId = crypto.randomUUID();
  const clientA = crypto.randomUUID();
  const clientB = crypto.randomUUID();
  const clientC = crypto.randomUUID();
  const clientD = crypto.randomUUID();
  const productA = crypto.randomUUID();
  const productB = crypto.randomUUID();
  const productC = crypto.randomUUID();
  const invoiceA = crypto.randomUUID();
  const invoiceB = crypto.randomUUID();
  const invoiceC = crypto.randomUUID();
  const invoiceD = crypto.randomUUID();

  await db.batch([
    db.prepare(`INSERT INTO companies (
      id, owner_email, name, legal_name, tax_number, phone, email, address, city, country,
      currency, brand_color, logo_key, invoice_prefix, next_invoice_number, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, ?, ?, ?)`)
      .bind(companyId, ownerEmail, "Nova Conseil", "Nova Conseil SARL", "M072614598321A", "+237 6 99 00 00 00", ownerEmail, "Bastos, avenue de l’Indépendance", "Yaoundé", "Cameroun", "XAF", "#4F46E5", "FAC", 76, now),
    db.prepare("INSERT INTO clients (id, company_id, name, email, phone, address, tax_number, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?)")
      .bind(clientA, companyId, "Kivu Construction", "comptabilite@kivu-construction.cm", "+237 6 70 21 46 03", "Bonapriso, Douala", "M052314773290X", now),
    db.prepare("INSERT INTO clients (id, company_id, name, email, phone, address, tax_number, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?)")
      .bind(clientB, companyId, "Cabinet Mbarga & Associés", "contact@mbarga-associes.cm", "+237 6 77 52 80 14", "Hippodrome, Yaoundé", "M061812468521P", now),
    db.prepare("INSERT INTO clients (id, company_id, name, email, phone, address, tax_number, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?)")
      .bind(clientC, companyId, "Hôtel des Palmes", "direction@hoteldespalmes.cm", "+237 6 96 18 22 41", "Kribi Centre", "M042010392874L", now),
    db.prepare("INSERT INTO clients (id, company_id, name, email, phone, address, tax_number, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?)")
      .bind(clientD, companyId, "Association Horizon", "finance@horizon-afrique.org", "+237 6 55 04 91 20", "Mvan, Yaoundé", "P088900102341N", now),
    db.prepare("INSERT INTO products (id, company_id, name, description, unit_price, tax_rate, unit, active, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 1, ?)")
      .bind(productA, companyId, "Conseil stratégique", "Mission de conseil et accompagnement", 350000, 19.25, "forfait", now),
    db.prepare("INSERT INTO products (id, company_id, name, description, unit_price, tax_rate, unit, active, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 1, ?)")
      .bind(productB, companyId, "Formation professionnelle", "Session de formation en entreprise", 125000, 19.25, "jour", now),
    db.prepare("INSERT INTO products (id, company_id, name, description, unit_price, tax_rate, unit, active, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 1, ?)")
      .bind(productC, companyId, "Support mensuel", "Assistance, maintenance et suivi", 85000, 19.25, "mois", now),
    db.prepare("INSERT INTO invoices (id, company_id, client_id, number, issue_date, due_date, status, currency, notes, subtotal, tax_total, total, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'XAF', ?, ?, ?, ?, ?)")
      .bind(invoiceA, companyId, clientA, "FAC-2026-0071", isoDate(-64), isoDate(-34), "paid", "Merci pour votre confiance.", 1250000, 240625, 1490625, now),
    db.prepare("INSERT INTO invoices (id, company_id, client_id, number, issue_date, due_date, status, currency, notes, subtotal, tax_total, total, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'XAF', ?, ?, ?, ?, ?)")
      .bind(invoiceB, companyId, clientB, "FAC-2026-0072", isoDate(-42), isoDate(-12), "overdue", "Paiement par virement bancaire.", 420000, 80850, 500850, now),
    db.prepare("INSERT INTO invoices (id, company_id, client_id, number, issue_date, due_date, status, currency, notes, subtotal, tax_total, total, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'XAF', ?, ?, ?, ?, ?)")
      .bind(invoiceC, companyId, clientC, "FAC-2026-0073", isoDate(-18), isoDate(12), "sent", "Échéance à 30 jours.", 850000, 163625, 1013625, now),
    db.prepare("INSERT INTO invoices (id, company_id, client_id, number, issue_date, due_date, status, currency, notes, subtotal, tax_total, total, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, 'XAF', ?, ?, ?, ?, ?)")
      .bind(invoiceD, companyId, clientD, "FAC-2026-0074", isoDate(-4), isoDate(26), "draft", "Brouillon à valider.", 350000, 67375, 417375, now),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceA, productA, "Conseil stratégique — phase 1", 3, 350000, 19.25, 1050000, 202125, 1252125),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceA, productB, "Atelier de restitution", 1.6, 125000, 19.25, 200000, 38500, 238500),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceB, productB, "Formation des équipes", 2, 125000, 19.25, 250000, 48125, 298125),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceB, productC, "Support et documentation", 2, 85000, 19.25, 170000, 32725, 202725),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceC, productA, "Mission d’optimisation", 2, 350000, 19.25, 700000, 134750, 834750),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceC, productB, "Formation équipe finance", 1.2, 125000, 19.25, 150000, 28875, 178875),
    db.prepare("INSERT INTO invoice_items (id, invoice_id, product_id, description, quantity, unit_price, tax_rate, line_subtotal, line_tax, line_total) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
      .bind(crypto.randomUUID(), invoiceD, productA, "Diagnostic organisationnel", 1, 350000, 19.25, 350000, 67375, 417375),
  ]);

  const created = await db.prepare("SELECT * FROM companies WHERE id = ? LIMIT 1").bind(companyId).first<CompanyRow>();
  if (!created) throw new Error("Impossible d’initialiser l’espace entreprise.");
  return created;
}

export function safeText(value: unknown, max = 180) {
  return String(value ?? "").trim().slice(0, max);
}

export function safeAmount(value: unknown, max = 1_000_000_000) {
  const amount = Number(value);
  if (!Number.isFinite(amount) || amount < 0) return 0;
  return Math.min(Math.round(amount), max);
}

export function safeRate(value: unknown) {
  const rate = Number(value);
  if (!Number.isFinite(rate) || rate < 0) return 0;
  return Math.min(rate, 100);
}

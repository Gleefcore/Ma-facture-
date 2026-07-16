import { index, integer, real, sqliteTable, text, uniqueIndex } from "drizzle-orm/sqlite-core";

export const companies = sqliteTable(
  "companies",
  {
    id: text("id").primaryKey(),
    ownerEmail: text("owner_email").notNull(),
    name: text("name").notNull(),
    legalName: text("legal_name").notNull(),
    taxNumber: text("tax_number").notNull(),
    phone: text("phone").notNull(),
    email: text("email").notNull(),
    address: text("address").notNull(),
    city: text("city").notNull(),
    country: text("country").notNull(),
    currency: text("currency").notNull().default("XAF"),
    brandColor: text("brand_color").notNull().default("#4F46E5"),
    logoKey: text("logo_key"),
    invoicePrefix: text("invoice_prefix").notNull().default("FAC"),
    nextInvoiceNumber: integer("next_invoice_number").notNull().default(76),
    createdAt: text("created_at").notNull(),
  },
  (table) => [uniqueIndex("companies_owner_email_idx").on(table.ownerEmail)],
);

export const clients = sqliteTable(
  "clients",
  {
    id: text("id").primaryKey(),
    companyId: text("company_id").notNull(),
    name: text("name").notNull(),
    email: text("email").notNull(),
    phone: text("phone").notNull(),
    address: text("address").notNull(),
    taxNumber: text("tax_number").notNull(),
    status: text("status").notNull().default("active"),
    createdAt: text("created_at").notNull(),
  },
  (table) => [index("clients_company_id_idx").on(table.companyId)],
);

export const products = sqliteTable(
  "products",
  {
    id: text("id").primaryKey(),
    companyId: text("company_id").notNull(),
    name: text("name").notNull(),
    description: text("description").notNull(),
    unitPrice: integer("unit_price").notNull(),
    taxRate: real("tax_rate").notNull().default(19.25),
    unit: text("unit").notNull().default("forfait"),
    active: integer("active", { mode: "boolean" }).notNull().default(true),
    createdAt: text("created_at").notNull(),
  },
  (table) => [index("products_company_id_idx").on(table.companyId)],
);

export const invoices = sqliteTable(
  "invoices",
  {
    id: text("id").primaryKey(),
    companyId: text("company_id").notNull(),
    clientId: text("client_id").notNull(),
    number: text("number").notNull(),
    issueDate: text("issue_date").notNull(),
    dueDate: text("due_date").notNull(),
    status: text("status").notNull().default("draft"),
    currency: text("currency").notNull().default("XAF"),
    notes: text("notes").notNull().default(""),
    subtotal: integer("subtotal").notNull(),
    taxTotal: integer("tax_total").notNull(),
    total: integer("total").notNull(),
    createdAt: text("created_at").notNull(),
  },
  (table) => [
    index("invoices_company_id_idx").on(table.companyId),
    index("invoices_client_id_idx").on(table.clientId),
    uniqueIndex("invoices_company_number_idx").on(table.companyId, table.number),
  ],
);

export const invoiceItems = sqliteTable(
  "invoice_items",
  {
    id: text("id").primaryKey(),
    invoiceId: text("invoice_id").notNull(),
    productId: text("product_id"),
    description: text("description").notNull(),
    quantity: real("quantity").notNull(),
    unitPrice: integer("unit_price").notNull(),
    taxRate: real("tax_rate").notNull(),
    lineSubtotal: integer("line_subtotal").notNull(),
    lineTax: integer("line_tax").notNull(),
    lineTotal: integer("line_total").notNull(),
  },
  (table) => [index("invoice_items_invoice_id_idx").on(table.invoiceId)],
);

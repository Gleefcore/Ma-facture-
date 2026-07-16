import { ensureTenant, jsonError, safeText } from "@/lib/server-data";

export async function POST(request: Request) {
  try {
    const company = await ensureTenant(request);
    const payload = await request.json() as Record<string, unknown>;
    const name = safeText(payload.name, 120);
    if (name.length < 2) return jsonError(new Error("Le nom du client est requis."), 400);

    const client = {
      id: crypto.randomUUID(),
      company_id: company.id,
      name,
      email: safeText(payload.email, 160),
      phone: safeText(payload.phone, 40),
      address: safeText(payload.address, 220),
      tax_number: safeText(payload.tax_number, 80),
      status: "active",
      created_at: new Date().toISOString(),
    };

    const { env } = await import("cloudflare:workers");
    await env.DB.prepare(`INSERT INTO clients
      (id, company_id, name, email, phone, address, tax_number, status, created_at)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`)
      .bind(client.id, client.company_id, client.name, client.email, client.phone, client.address, client.tax_number, client.status, client.created_at)
      .run();
    return Response.json({ client }, { status: 201 });
  } catch (error) {
    return jsonError(error);
  }
}

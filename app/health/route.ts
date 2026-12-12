import postgres from "postgres";
import { NextResponse, connection } from "next/server";

export async function GET() {
  await connection();

  const connectionString =
    process.env.DATABASE_URL ||
    process.env.POSTGRES_URL ||
    process.env.POSTGRES_PRISMA_URL;

  if (!connectionString) {
    return NextResponse.json(
      { status: "warning", database: "not_configured", name: "Awan Pratama", nim: "241011700959" },
      { status: 503 }
    );
  }

  try {
    const sql = postgres(connectionString, { ssl: "require" });
    await sql`select 1 as healthy`;
    await sql.end({ timeout: 5 });
    return NextResponse.json({
      status: "healthy",
      database: "connected",
      name: "Awan Pratama",
      nim: "241011700959",
    });
  } catch (error) {
    return NextResponse.json(
      {
        status: "unhealthy",
        database: "disconnected",
        name: "Awan Pratama",
        nim: "241011700959",
      },
      { status: 503 }
    );
  }
}

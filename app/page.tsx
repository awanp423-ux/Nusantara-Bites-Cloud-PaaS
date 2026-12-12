import { revalidatePath } from "next/cache";
import { connection } from "next/server";
import postgres from "postgres";

function getConnectionString() {
  return (
    process.env.DATABASE_URL ||
    process.env.POSTGRES_URL ||
    process.env.POSTGRES_PRISMA_URL
  );
}

async function getProducts() {
  const connectionString = getConnectionString();
  if (!connectionString) return [];
  const sql = postgres(connectionString, { ssl: "require" });
  await sql`create table if not exists products (
    id serial primary key,
    name text not null,
    price integer not null,
    category text not null,
    created_at timestamp default current_timestamp
  )`;
  return sql`select id, name, price, category from products order by id desc`;
}

export default async function Home() {
  await connection();
  const connectionString = getConnectionString();
  let products: Awaited<ReturnType<typeof getProducts>> = [];
  try {
    products = await getProducts();
  } catch (error) {
    console.error(error);
  }

  async function addProduct(formData: FormData) {
    "use server";
    const connectionString = getConnectionString();
    if (!connectionString) return;

    const name = String(formData.get("name") || "").trim();
    const price = Number(formData.get("price"));
    const category = String(formData.get("category") || "Makanan").trim();
    if (!name || !Number.isFinite(price) || price < 0) return;

    const sql = postgres(connectionString, { ssl: "require" });
    await sql`create table if not exists products (
      id serial primary key,
      name text not null,
      price integer not null,
      category text not null,
      created_at timestamp default current_timestamp
    )`;
    await sql`insert into products (name, price, category) values (${name}, ${price}, ${category})`;
    revalidatePath("/");
  }

  return (
    <main className="min-h-screen bg-[#fffaf0] text-[#20231f]">
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-5 py-5">
        <div className="flex items-center gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-full bg-[#245b45] text-xl">
            🌿
          </div>
          <div>
            <p className="text-lg font-black tracking-tight">Nusantara Bites</p>
            <p className="text-xs font-semibold text-[#748078]">
              UMKM rasa Indonesia
            </p>
          </div>
        </div>
        <span className="rounded-full border border-[#dbe3dc] bg-white px-4 py-2 text-xs font-bold text-[#245b45]">
          Awan Pratama · 241011700959
        </span>
      </nav>

      <section className="mx-auto max-w-6xl px-5 pb-16">
        <div className="relative overflow-hidden rounded-[28px] bg-[#245b45] px-7 py-10 text-white md:px-12 md:py-14">
          <div className="absolute right-[-60px] top-[-80px] h-72 w-72 rounded-full border-[45px] border-white/5" />
          <div className="relative max-w-xl">
            <span className="mb-5 inline-block rounded-full bg-[#f3c969] px-4 py-2 text-xs font-black uppercase tracking-[.18em] text-[#245b45]">
              Camilan Nusantara
            </span>
            <h1 className="text-4xl font-black leading-[1.05] md:text-6xl">
              Rasa lokal,
              <br />cerita tiap gigitan.
            </h1>
            <p className="mt-5 max-w-md text-sm leading-7 text-white/75 md:text-base">
              Camilan pilihan yang dibuat rumahan, dikemas hangat, dan menghidupkan
              cita rasa Nusantara.
            </p>
          </div>
        </div>

        <div className="mt-8 grid gap-8 lg:grid-cols-[380px_1fr]">
          <aside className="h-fit rounded-3xl border border-[#e8e1d2] bg-white p-6 shadow-[0_18px_60px_rgba(60,74,65,.08)]">
            <div className="mb-5">
              <p className="text-xs font-bold uppercase tracking-[.16em] text-[#b17538]">
                Katalog baru
              </p>
              <h2 className="mt-1 text-2xl font-black">Tambah produk</h2>
            </div>
            <form action={addProduct} className="space-y-4">
              <label className="block text-sm font-bold">
                Nama produk
                <input
                  name="name"
                  required
                  placeholder="Contoh: Kue Lapis Pandan"
                  className="mt-2 w-full rounded-xl border border-[#dde5df] bg-[#fbfdfb] px-4 py-3 font-medium outline-none focus:border-[#245b45]"
                />
              </label>
              <label className="block text-sm font-bold">
                Harga
                <input
                  name="price"
                  required
                  type="number"
                  min="0"
                  step="500"
                  placeholder="25000"
                  className="mt-2 w-full rounded-xl border border-[#dde5df] bg-[#fbfdfb] px-4 py-3 font-medium outline-none focus:border-[#245b45]"
                />
              </label>
              <label className="block text-sm font-bold">
                Kategori
                <select
                  name="category"
                  className="mt-2 w-full rounded-xl border border-[#dde5df] bg-[#fbfdfb] px-4 py-3 font-medium outline-none focus:border-[#245b45]"
                >
                  <option>Kue Tradisional</option>
                  <option>Camilan Gurih</option>
                  <option>Minuman</option>
                  <option>Paket Hampers</option>
                </select>
              </label>
              <button
                type="submit"
                className="w-full rounded-xl bg-[#e69b3c] px-5 py-3.5 text-sm font-black text-white shadow-lg shadow-orange-900/10 transition hover:bg-[#c9822e]"
              >
                Simpan ke katalog
              </button>
            </form>
          </aside>

          <section>
            <div className="mb-5 flex items-end justify-between">
              <div>
                <p className="text-xs font-bold uppercase tracking-[.16em] text-[#b17538]">
                  Pilihan pelanggan
                </p>
                <h2 className="mt-1 text-2xl font-black">Produk terbaru</h2>
              </div>
              <span className="rounded-full bg-[#edf4ef] px-3 py-1.5 text-xs font-bold text-[#245b45]">
                {products.length} produk
              </span>
            </div>

            {!connectionString ? (
              <div className="rounded-2xl border border-dashed border-[#d4c9b2] bg-white p-8 text-sm text-[#73796f]">
                Belum ada koneksi database. Hubungkan Postgres pada Vercel
                Marketplace untuk menampilkan dan menyimpan produk.
              </div>
            ) : products.length === 0 ? (
              <div className="rounded-2xl border border-dashed border-[#d4c9b2] bg-white p-8 text-sm text-[#73796f]">
                Belum ada produk. Tambahkan produk pertama Anda.
              </div>
            ) : (
              <div className="grid gap-4 sm:grid-cols-2">
                {products.map((product) => (
                  <article
                    key={product.id}
                    className="group rounded-2xl border border-[#ece6d8] bg-white p-5 transition hover:-translate-y-1 hover:shadow-xl"
                  >
                    <div className="mb-5 flex h-28 items-center justify-center rounded-xl bg-[#f6f0df] text-5xl">
                      {product.category === "Minuman"
                        ? "🍵"
                        : product.category === "Camilan Gurih"
                        ? "🥨"
                        : "🍰"}
                    </div>
                    <p className="text-xs font-bold uppercase tracking-wider text-[#9a7a4a]">
                      {product.category}
                    </p>
                    <h3 className="mt-1 text-lg font-black">{product.name}</h3>
                    <p className="mt-2 text-[#245b45] font-black">
                      Rp{" "}
                      {Number(product.price).toLocaleString("id-ID")}
                    </p>
                  </article>
                ))}
              </div>
            )}
          </section>
        </div>

        <footer className="mt-12 flex flex-wrap justify-between gap-3 border-t border-[#e7e0d1] pt-5 text-xs font-semibold text-[#7b817a]">
          <span>© 2026 Nusantara Bites</span>
          <span>Awan Pratama · 241011700959</span>
        </footer>
      </section>
    </main>
  );
}

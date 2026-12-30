import { test, expect } from "@playwright/test";
import { globSync, readFileSync } from "node:fs";
import { gzipSync } from "node:zlib";

for (const file of globSync("**/*.html", { cwd: "dist" })) {
  const path = "/" + file.replace(/index\.html$/, "");
  test(
    "CSP, liên kết và dung lượng " + path,
    async ({ page, request, baseURL }) => {
      const errors: string[] = [];
      const sizes: Promise<{ js: number; total: number }>[] = [];
      page.on("console", (msg) => {
        if (/content.security.policy|CSP/i.test(msg.text()))
          errors.push(msg.text());
      });
      page.on("pageerror", (error) => errors.push(error.message));
      page.on("requestfailed", (r) => errors.push(r.url()));
      page.on("response", (r) => {
        if (!r.ok() || new URL(r.url()).origin !== baseURL)
          errors.push(r.url());
        sizes.push(
          r.body().then((body) => {
            const total = gzipSync(body).length;
            return {
              total,
              js: r.request().resourceType() === "script" ? total : 0,
            };
          }),
        );
      });
      await page.setViewportSize({ width: 1440, height: 900 });
      const response = await page.goto(path);
      expect(response?.headers()["content-security-policy"]).toContain(
        "script-src 'self' 'sha256-",
      );
      await page.evaluate(() => document.fonts.ready.then(() => true));
      await page.waitForLoadState("networkidle");
      expect(errors).toEqual([]);
      const assets = await Promise.all(sizes);
      const inline = await page.locator("script:not([src])").allTextContents();
      expect(Buffer.byteLength(inline[0])).toBeLessThanOrEqual(2000);
      const js =
        inline.reduce((n, s) => n + gzipSync(s).length, 0) +
        assets.reduce((n, a) => n + a.js, 0);
      expect(js).toBeLessThanOrEqual(path === "/" ? 50000 : 15000);
      expect(assets.reduce((n, a) => n + a.total, 0)).toBeLessThanOrEqual(
        path === "/" ? 600000 : 300000,
      );
      for (const url of await page
        .locator("a")
        .evaluateAll((links) =>
          links.map((a) => (a as HTMLAnchorElement).href),
        )) {
        const target = new URL(url);
        expect(target.origin).toBe(baseURL);
        const res = await request.get(url);
        expect(res.ok(), url).toBeTruthy();
        if (target.hash)
          expect(await res.text()).toContain(
            'id="' + target.hash.slice(1) + '"',
          );
      }
      for (const width of [360, 390, 1920]) {
        await page.setViewportSize({ width, height: 840 });
        expect(
          await page.evaluate(() => document.documentElement.scrollWidth),
        ).toBe(width);
      }
    },
  );
}

test("Hệ thống, năm chủ đề và lưu lựa chọn", async ({ page }) => {
  await page.emulateMedia({ colorScheme: "dark" });
  await page.goto("/");
  const root = page.locator("html");
  const theme = page.getByRole("combobox");
  await expect(root).toHaveCSS("color-scheme", "dark");
  await page.emulateMedia({ colorScheme: "light" });
  await expect(root).toHaveCSS("color-scheme", "light");
  const css = readFileSync("src/styles/mau-sac.css", "utf8");
  for (const id of ["sang", "giay_am", "nga", "dong_co", "dark"]) {
    await theme.selectOption(id);
    await page.reload();
    await expect(root).toHaveAttribute("data-chu-de", id);
    const block = css.split('data-chu-de="' + id + '"] {')[1].split("}")[0];
    const colors = [...block.matchAll(/(--color-[\w-]+): ([^;]+);/g)];
    expect(colors).toHaveLength(12);
    // Bản dựng có thể rút gọn mã hex và đổi cú pháp rgb.
    const differences = await root.evaluate(
      (el, tokens) => {
        const style = getComputedStyle(el);
        const probe = document.createElement("span");
        el.append(probe);
        const normalize = (color: string) => {
          probe.style.color = color;
          return getComputedStyle(probe).color;
        };
        const mismatch = tokens.filter(([, key, expected]) => {
          const actual = style.getPropertyValue(key).trim();
          return !actual || normalize(actual) !== normalize(expected);
        });
        probe.remove();
        return mismatch;
      },
      colors.map((match) => Array.from(match)),
    );
    expect(differences).toEqual([]);
  }
  await theme.selectOption({ value: "" });
  await page.reload();
  await expect(root).not.toHaveAttribute("data-chu-de");
});

test("Hai phông tiếng Việt và trang 404", async ({ page }) => {
  await page.goto("/");
  for (const family of ["Source Serif 4", "Be Vietnam Pro"]) {
    expect(
      await page.evaluate(
        async (name) =>
          (await document.fonts.load('24px "' + name + '"', "ộữẵ")).length,
        family,
      ),
    ).toBeGreaterThan(0);
  }
  expect((await page.goto("/missing"))?.status()).toBe(404);
  await expect(page.getByRole("heading")).toHaveText("404");
});

test.describe("Không JavaScript", () => {
  test.use({ javaScriptEnabled: false, colorScheme: "dark" });
  test("Đọc và điều hướng", async ({ page }) => {
    await page.goto("/");
    await expect(page.locator("html")).toHaveCSS("color-scheme", "dark");
    await expect(page.locator("h1")).toBeVisible();
    await page.getByRole("link", { name: "Tải" }).click();
    await expect(page.locator("h1")).toHaveText("Tải");
  });
});

test("Nhảy tới nội dung bằng bàn phím", async ({ page }) => {
  await page.goto("/");
  const skip = page.locator(".skip");
  await skip.focus();
  await page.keyboard.press("Enter");
  await expect(page.getByRole("main")).toBeFocused();
});

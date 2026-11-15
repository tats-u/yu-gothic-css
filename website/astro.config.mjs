// @ts-check
import { fileURLToPath } from "node:url";
import { defineConfig, fontProviders } from "astro/config";

const npmProvider = fontProviders.npm({ remote: false });
const resolveNpmFont = npmProvider.resolveFont.bind(npmProvider);

// unifont returns file: URLs, but Astro 7.4 expects absolute filesystem paths.
/** @param {Parameters<typeof resolveNpmFont>[0]} options */
npmProvider.resolveFont = async (options) => {
  const result = await resolveNpmFont(options);
  if (!result) return result;

  return {
    ...result,
    fonts: result.fonts.map((font) => ({
      ...font,
      src: font.src.map((source) =>
        "url" in source && source.url.startsWith("file:")
          ? { ...source, url: fileURLToPath(source.url) }
          : source,
      ),
    })),
  };
};

// https://astro.build/config
export default defineConfig({
  base: "/yu-gothic-css/",
  fonts: [
    {
      name: "Inter Variable",
      cssVariable: "--font-inter",
      provider: npmProvider,
      options: {
        package: "@fontsource-variable/inter",
      },
      fallbacks: [],
    },
    {
      name: "Roboto",
      cssVariable: "--font-roboto",
      provider: npmProvider,
      options: {
        package: "@fontsource-variable/roboto",
        file: "index.css",
      },
      fallbacks: [],
    },
    {
      name: "Noto Sans JP",
      cssVariable: "--font-noto",
      provider: npmProvider,
      options: {
        package: "@fontsource-variable/noto-sans-jp",
        file: "index.css",
      },
      fallbacks: [],
    },
  ],
});

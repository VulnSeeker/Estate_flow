export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        stone: {
          bg: "#F7F5F2", surface: "#FFFFFF", border: "#E7E5E4",
          ink: "#1C1917", ink2: "#57534E", muted: "#78716C",
        },
        teal: {
          DEFAULT: "#0F766E", light: "#CCFBF1", dark: "#115E59",
        },
        amber: { DEFAULT: "#B45309", light: "#FEF3C7" },
        forest: { DEFAULT: "#15803D", light: "#DCFCE7" },
      },
      fontFamily: { sans: ["Inter", "system-ui", "sans-serif"], mono: ["JetBrains Mono", "monospace"] },
    },
  },
  plugins: [],
};

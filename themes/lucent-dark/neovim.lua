return {
  {
    "omacom/aether.nvim",
    branch = "v3",
    name = "aether",
    priority = 1000,
    opts = {
      colors = {
        bg = "#1C1C1E",
        dark_bg = "#161618",
        darker_bg = "#101012",
        lighter_bg = "#2C2C2E",

        fg = "#F5F5F7",
        dark_fg = "#8E8E93",
        light_fg = "#D1D1D6",
        bright_fg = "#FFFFFF",
        muted = "#636366",

        red = "#FF4245",
        yellow = "#FFD600",
        orange = "#FF9230",
        green = "#30D158",
        cyan = "#6AC4DC",
        blue = "#0091FF",
        magenta = "#BF8CF2",
        brown = "#B78A66",

        bright_red = "#FF6961",
        bright_yellow = "#FFE066",
        bright_green = "#5FE07F",
        bright_cyan = "#8FD6E8",
        bright_blue = "#5CB8FF",
        bright_magenta = "#D4AEF7",

        accent = "#0091FF",
        cursor = "#FFFFFF",
        foreground = "#F5F5F7",
        background = "#1C1C1E",
        selection = "#264A73",
        selection_foreground = "#FFFFFF",
        selection_background = "#264A73",
      },
    },
  },
  {
    "LazyVim/LazyVim",
    opts = {
      colorscheme = "aether",
    },
  },
}

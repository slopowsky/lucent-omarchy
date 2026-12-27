return {
  {
    "omacom/aether.nvim",
    branch = "v3",
    name = "aether",
    priority = 1000,
    opts = {
      colors = {
        bg = "#F5F5F7",
        dark_bg = "#EEEEF0",
        darker_bg = "#E5E5EA",
        lighter_bg = "#FFFFFF",

        fg = "#1D1D1F",
        dark_fg = "#86868B",
        light_fg = "#3A3A3C",
        bright_fg = "#000000",
        muted = "#AEAEB2",

        red = "#D70015",
        yellow = "#A16A00",
        orange = "#C55300",
        green = "#008932",
        cyan = "#008198",
        blue = "#0066D6",
        magenta = "#A02CB0",
        brown = "#956D51",

        bright_red = "#E9152D",
        bright_yellow = "#8A5A00",
        bright_green = "#007A2C",
        bright_cyan = "#007EAE",
        bright_blue = "#1E6EF4",
        bright_magenta = "#B02FC2",

        accent = "#0066D6",
        cursor = "#000000",
        foreground = "#1D1D1F",
        background = "#F5F5F7",
        selection = "#CCE4FF",
        selection_foreground = "#000000",
        selection_background = "#CCE4FF",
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

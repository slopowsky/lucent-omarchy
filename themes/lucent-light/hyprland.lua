-- Lucent light: frosted glass windows for Omarchy 4.6.3
local active_border_color = "rgba(00000024)"
local inactive_border_color = "rgba(00000010)"

hl.config({
  general = {
    border_size = 1,
    -- The hairline border is only 1px, so keep a generous invisible grab band
    -- around it and show the resize cursor there.
    resize_on_border = true,
    extend_border_grab_area = 16,
    hover_icon_on_border = true,
    gaps_in = 6,
    gaps_out = 12,
    col = {
      active_border = active_border_color,
      inactive_border = inactive_border_color,
    },

    -- Pull floating windows flush to nearby edges while dragging (Mouse Edge-Snap).
    snap = {
      enabled = true,
      window_gap = 12,
      monitor_gap = 12,
      border_overlap = false,
    },
  },

  group = {
    col = {
      border_active = active_border_color,
      border_inactive = inactive_border_color,
    },
  },

  decoration = {
    rounding = 14,
    rounding_power = 2.4,
    active_opacity = 1.0,
    inactive_opacity = 0.94,
    dim_inactive = true,
    dim_strength = 0.04,

    blur = {
      enabled = true,
      size = 10,
      passes = 3,
      noise = 0.015,
      contrast = 0.95,
      brightness = 1.05,
      vibrancy = 0.16,
      vibrancy_darkness = 0.0,
      xray = false,
      popups = true,
    },

    -- Soft, wide, diffused drop shadow so floating windows sit above the desktop.
    shadow = {
      enabled = true,
      range = 30,
      render_power = 3,
      color = "rgba(00000028)",
      color_inactive = "rgba(00000014)",
      offset = "0 8",
    },
  },
})

-- Blur the wallpaper behind translucent shell surfaces (bar, menus, launcher,
-- notifications, OSD, dialogs, dock) even when the Glassy toggles are off.
hl.layer_rule({
  match = { namespace = "^(omarchy-bar|omarchy-menu|omarchy-notifications|omarchy-osd|omarchy-polkit|omarchy-reminders|omarchy-clipboard|omarchy-emojis|omarchy-image-selector|omarchy-keyboard-panel|omarchy-network-qr|omarchy-dock|omarchy-dock-apps)$" },
  blur = true,
  ignore_alpha = 0.2,
})

-- Fluid, calm motion. Theme files load after Omarchy's look'n'feel defaults
-- (default/hypr/omarchy.lua), so these curves and animations replace the
-- defaults only while a Lucent theme is active. Speed is in tenths of a second.
-- Note: a theme installed with `omarchy theme install <git-url>` has its *.lua
-- files dropped by omarchy-theme-set; install Lucent with ./install.sh.
hl.curve("lucentSpring", { type = "bezier", points = { { 0.18, 1.02 }, { 0.22, 1 } } })
hl.curve("lucentGlide", { type = "bezier", points = { { 0.22, 1 }, { 0.36, 1 } } })
hl.curve("lucentEase", { type = "bezier", points = { { 0.4, 0 }, { 0.2, 1 } } })
hl.curve("lucentOut", { type = "bezier", points = { { 0.4, 0 }, { 1, 1 } } })

hl.animation({ leaf = "windows", enabled = true, speed = 4.2, bezier = "lucentSpring" })
hl.animation({ leaf = "windowsIn", enabled = true, speed = 4.0, bezier = "lucentSpring", style = "popin 92%" })
hl.animation({ leaf = "windowsOut", enabled = true, speed = 2.4, bezier = "lucentOut", style = "popin 94%" })
hl.animation({ leaf = "windowsMove", enabled = true, speed = 4.2, bezier = "lucentGlide" })
hl.animation({ leaf = "fadeIn", enabled = true, speed = 2.2, bezier = "lucentGlide" })
hl.animation({ leaf = "fadeOut", enabled = true, speed = 1.8, bezier = "lucentOut" })
hl.animation({ leaf = "fade", enabled = true, speed = 2.6, bezier = "lucentEase" })
hl.animation({ leaf = "border", enabled = true, speed = 4.0, bezier = "lucentGlide" })
hl.animation({ leaf = "layers", enabled = true, speed = 3.6, bezier = "lucentGlide" })
hl.animation({ leaf = "layersIn", enabled = true, speed = 3.4, bezier = "lucentGlide", style = "fade" })
hl.animation({ leaf = "layersOut", enabled = true, speed = 1.8, bezier = "lucentOut", style = "fade" })
hl.animation({ leaf = "fadeLayersIn", enabled = true, speed = 2.0, bezier = "lucentGlide" })
hl.animation({ leaf = "fadeLayersOut", enabled = true, speed = 1.6, bezier = "lucentOut" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 4.0, bezier = "lucentGlide", style = "slidefade 12%" })

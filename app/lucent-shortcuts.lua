-- Lucent Familiar Shortcuts (opt-in, managed by Lucent Settings).
-- Loaded from ~/.config/hypr/bindings.lua, which Omarchy reads after its own
-- default bindings, so these are added on top and never remove core keys.
--
-- Omarchy already uses Super the way many switchers expect:
--   Super + C / V / X / A   copy, paste, cut, select all (Ctrl+Shift in terminals)
--   Super + W / Super + Q   close window
--   Super + M               minimize window to the dock
--   Super + Space           Omarchy menu
--   Alt + Tab               next window
-- This file only adds shortcuts that Omarchy 4.6.3 leaves unbound:

-- Super + H: hide (minimize) the focused window to the dock.
o.bind("SUPER + H", "Minimize window to the dock", "omarchy-hyprland-window-minimize")

-- Super + Shift + H: open Lucent Settings.
o.bind("SUPER + SHIFT + H", "Lucent Settings", "lucent-settings")

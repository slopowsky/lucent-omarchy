-- Lucent touchpad feel (opt-in, managed by lucent-gestures).
-- Loaded from a marked block at the end of ~/.config/hypr/input.lua, which
-- Omarchy reads after its own input defaults and touchpad gestures, so these
-- settings replace the defaults only while the block is present.
--
--   input:touchpad:natural_scroll = true
--   input:touchpad:scroll_factor  = 0.6
--   3-finger horizontal swipe     = live workspace swipe that follows the fingers

hl.config({
  input = {
    touchpad = {
      natural_scroll = true,
      scroll_factor = 0.6,
    },
  },
})

-- Omarchy binds 3-finger left/right to workspace jumps that land when the
-- swipe ends. Hyprland rejects a second gesture on the same fingers and
-- direction, so unset those two first, then add the live horizontal swipe.
-- Guarded: an older Hyprland without the Lua gesture API keeps Omarchy's own.
if type(hl.gesture) == "function" then
  pcall(hl.gesture, { fingers = 3, direction = "left", action = "unset" })
  pcall(hl.gesture, { fingers = 3, direction = "right", action = "unset" })
  local ok = pcall(hl.gesture, { fingers = 3, direction = "horizontal", action = "workspace" })
  if not ok then
    io.stderr:write("lucent-input.lua: live workspace swipe unavailable; keeping Omarchy gestures\n")
  end
end

-- Four-finger spread or pinch shows the desktop on the active workspace, and
-- doing it again brings the windows back (lucent-show-desktop). Guarded so a
-- Hyprland build without pinch gestures keeps loading the rest of this file.
if type(hl.gesture) == "function" then
  local function show_desktop()
    hl.exec_cmd((os.getenv("HOME") or "") .. "/.local/bin/lucent-show-desktop toggle")
  end
  pcall(hl.gesture, { fingers = 4, direction = "pinchout", action = show_desktop })
  pcall(hl.gesture, { fingers = 4, direction = "pinchin", action = show_desktop })
end

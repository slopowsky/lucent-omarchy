-- Lucent window tools (managed by lucent-window-tools; on by default).
-- Original Lucent code, MIT License, Copyright (c) 2026 Slopowsky.
--
-- Loaded from a marked block at the end of ~/.config/hypr/bindings.lua, which
-- Omarchy reads after its own default bindings.
--
--   Ctrl + Alt + Left / Right        snap to the left / right half
--   Ctrl + Alt + Up / Down           snap to the top / bottom half
--   Ctrl + Alt + U / I               snap to the top-left / top-right quarter
--   Ctrl + Alt + J / K               snap to the bottom-left / bottom-right quarter
--   Ctrl + Alt + Return              maximize within the work area (again: restore)
--   Ctrl + Alt + C                   center
--   Ctrl + Alt + Backspace           restore the size and position before snapping
--   Super + `                        next window of the same application
--   Super + Shift + `                previous window of the same application
--   Super + Alt + D                  show the desktop / bring the windows back
--   Super + Ctrl + Space             emoji picker (replaces Omarchy's background
--                                    switcher on this combo; Super + Ctrl + W still opens it)
--   Drag a floating window to a screen edge   mouse edge-drag snapping (handled by lucent-edge-snap)

local home = os.getenv("HOME") or ""
local bin = home .. "/.local/bin/"

local function tool(name, args)
  return bin .. name .. (args and (" " .. args) or "")
end

local snaps = {
  { "CTRL + ALT + LEFT", "left", "Snap window left" },
  { "CTRL + ALT + RIGHT", "right", "Snap window right" },
  { "CTRL + ALT + UP", "top", "Snap window to top half" },
  { "CTRL + ALT + DOWN", "bottom", "Snap window to bottom half" },
  { "CTRL + ALT + U", "top-left", "Snap window to top-left quarter" },
  { "CTRL + ALT + I", "top-right", "Snap window to top-right quarter" },
  { "CTRL + ALT + J", "bottom-left", "Snap window to bottom-left quarter" },
  { "CTRL + ALT + K", "bottom-right", "Snap window to bottom-right quarter" },
  { "CTRL + ALT + RETURN", "maximize", "Maximize window in work area" },
  { "CTRL + ALT + C", "center", "Center window" },
  { "CTRL + ALT + BACKSPACE", "restore", "Restore window before snapping" },
}

for _, item in ipairs(snaps) do
  o.bind(item[1], item[2 + 1], tool("lucent-snap", item[2]))
end

o.bind("SUPER + grave", "Next window of the same app", tool("lucent-cycle-app", "next"))
o.bind("SUPER + SHIFT + grave", "Previous window of the same app", tool("lucent-cycle-app", "prev"))
o.bind("SUPER + ALT + D", "Show desktop", tool("lucent-show-desktop"))

-- Omarchy binds Super + Ctrl + Space to the background switcher, which is also
-- on Super + Ctrl + W. Replace only this combo so the emoji picker opens alone.
o.rebind("SUPER + CTRL + SPACE", "Emoji picker", tool("lucent-emoji"))

-- Mouse edge-drag snapping needs no binding: window-move drags (Super + left-drag
-- and floating titlebar drags) swallow the mouse release, so lucent-edge-snap watches
-- the active floating window over Hyprland's sockets and snaps it when a drag ends at an edge.

-- Start the edge-snap helper with the session. It exits right away when it is
-- already running, and it blocks on Hyprland's event socket while idle.
hl.on("hyprland.start", function()
  hl.exec_cmd(tool("lucent-window-tools", "start-daemon"))
end)

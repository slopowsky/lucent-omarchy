import QtQuick

// Lucent boot splash / login emblem.
//
// Installed by ./install-boot.sh in place of Omarchy's
// default/splash/ui/Logo.qml. The boot splash (ui/shell.qml), the greetd login
// screen (ui/greeter.qml) and the desktop startup cover
// (shell/startup-cover.qml) all load that file and set its "color" property,
// so this keeps the same contract: an Item with a "color" property, drawn
// inside the same wide, short box the wordmark used.
//
// A calm frosted-glass orb with a slowly breathing halo. Original artwork.
Item {
  id: emblem

  property color color

  width: 810
  height: 190

  readonly property real d: height * 0.92

  // Soft outer halo that breathes slowly.
  Rectangle {
    id: halo
    anchors.centerIn: parent
    width: emblem.d * 1.34
    height: width
    radius: width / 2
    color: "transparent"
    border.width: Math.max(1, emblem.d * 0.012)
    border.color: Qt.alpha(emblem.color, 0.28)

    SequentialAnimation on opacity {
      loops: Animation.Infinite
      NumberAnimation { from: 0.35; to: 0.9; duration: 2200; easing.type: Easing.InOutSine }
      NumberAnimation { from: 0.9; to: 0.35; duration: 2200; easing.type: Easing.InOutSine }
    }
    SequentialAnimation on scale {
      loops: Animation.Infinite
      NumberAnimation { from: 0.97; to: 1.03; duration: 2200; easing.type: Easing.InOutSine }
      NumberAnimation { from: 1.03; to: 0.97; duration: 2200; easing.type: Easing.InOutSine }
    }
  }

  // Frosted glass disc.
  Rectangle {
    id: orb
    anchors.centerIn: parent
    width: emblem.d
    height: width
    radius: width / 2
    gradient: Gradient {
      GradientStop { position: 0.0; color: Qt.lighter(emblem.color, 1.25) }
      GradientStop { position: 0.55; color: emblem.color }
      GradientStop { position: 1.0; color: Qt.darker(emblem.color, 1.35) }
    }
    border.width: Math.max(1, emblem.d * 0.018)
    border.color: Qt.rgba(1, 1, 1, 0.42)
    opacity: 0.92
  }

  // Specular highlight across the top of the glass.
  Rectangle {
    anchors.horizontalCenter: orb.horizontalCenter
    y: orb.y + orb.height * 0.10
    width: orb.width * 0.62
    height: orb.height * 0.30
    radius: height / 2
    gradient: Gradient {
      GradientStop { position: 0.0; color: Qt.rgba(1, 1, 1, 0.55) }
      GradientStop { position: 1.0; color: Qt.rgba(1, 1, 1, 0.0) }
    }
  }

  // Inner ring, like light refracting through the glass.
  Rectangle {
    anchors.centerIn: orb
    width: orb.width * 0.52
    height: width
    radius: width / 2
    color: "transparent"
    border.width: Math.max(1, emblem.d * 0.03)
    border.color: Qt.rgba(1, 1, 1, 0.70)
  }
}

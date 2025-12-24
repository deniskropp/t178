import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15

ApplicationWindow {
    id: root
    width: 1024
    height: 768
    visible: true
    title: "AI Tutoring System"
    
    // Bright and high-contrast color scheme
    property color primaryColor: "#007BFF"
    property color secondaryColor: "#6C757D"
    property color successColor: "#28A745"
    property color dangerColor: "#DC3545"
    property color warningColor: "#FFC107"
    property color lightColor: "#F8F9FA"
    property color darkColor: "#343A40"
    
    // Main layout
    ColumnLayout {
        anchors.fill: parent
        spacing: 20
        
        // Header
        Rectangle {
            id: header
            Layout.fillWidth: true
            height: 60
            color: primaryColor
            
            Text {
                anchors.centerIn: parent
                text: "AI Tutoring System"
                font.pixelSize: 24
                color: "white"
                font.bold: true
            }
        }
        
        // Main content area
        RowLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 20
            
            // Sidebar
            Rectangle {
                id: sidebar
                Layout.preferredWidth: 200
                Layout.fillHeight: true
                color: lightColor
                
                ColumnLayout {
                    anchors.fill: parent
                    spacing: 10
                    
                    Button {
                        text: "Dashboard"
                        Layout.fillWidth: true
                        Layout.margins: 10
                        background: Rectangle { color: primaryColor }
                        contentItem: Text {
                            text: parent.text
                            color: "white"
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }
                    }
                    
                    Button {
                        text: "Quizzes"
                        Layout.fillWidth: true
                        Layout.margins: 10
                        background: Rectangle { color: secondaryColor }
                        contentItem: Text {
                            text: parent.text
                            color: "white"
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }
                    }
                    
                    Button {
                        text: "Progress"
                        Layout.fillWidth: true
                        Layout.margins: 10
                        background: Rectangle { color: secondaryColor }
                        contentItem: Text {
                            text: parent.text
                            color: "white"
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }
                    }
                }
            }
            
            // Main content
            Rectangle {
                id: mainContent
                Layout.fillWidth: true
                Layout.fillHeight: true
                color: "white"
                
                // Placeholder for dynamic content
                Text {
                    anchors.centerIn: parent
                    text: "Welcome to AI Tutoring System!"
                    font.pixelSize: 20
                    color: darkColor
                }
            }
        }
    }
}
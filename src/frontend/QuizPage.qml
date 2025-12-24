import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15

Item {
    id: quizPage
    width: parent.width
    height: parent.height
    
    // Bright and high-contrast color scheme
    property color primaryColor: "#007BFF"
    property color secondaryColor: "#6C757D"
    property color successColor: "#28A745"
    property color dangerColor: "#DC3545"
    property color warningColor: "#FFC107"
    property color lightColor: "#F8F9FA"
    property color darkColor: "#343A40"
    
    ColumnLayout {
        anchors.fill: parent
        spacing: 20
        
        // Quiz header
        Rectangle {
            id: quizHeader
            Layout.fillWidth: true
            height: 60
            color: primaryColor
            
            Text {
                anchors.centerIn: parent
                text: "Quiz: " + (quizTitle || "Untitled Quiz")
                font.pixelSize: 20
                color: "white"
                font.bold: true
            }
        }
        
        // Quiz content
        Rectangle {
            id: quizContent
            Layout.fillWidth: true
            Layout.fillHeight: true
            color: lightColor
            
            ColumnLayout {
                anchors.fill: parent
                spacing: 10
                
                // Question
                Text {
                    text: questionText || "Question text goes here."
                    font.pixelSize: 18
                    color: darkColor
                    Layout.margins: 10
                }
                
                // Answer options
                ColumnLayout {
                    spacing: 10
                    
                    Button {
                        text: option1 || "Option 1"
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
                        text: option2 || "Option 2"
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
                        text: option3 || "Option 3"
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
                        text: option4 || "Option 4"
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
                
                // Submit button
                Button {
                    text: "Submit"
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
            }
        }
    }
}
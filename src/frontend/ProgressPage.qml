import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15

Item {
    id: progressPage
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
        
        // Progress header
        Rectangle {
            id: progressHeader
            Layout.fillWidth: true
            height: 60
            color: primaryColor
            
            Text {
                anchors.centerIn: parent
                text: "Progress Tracking"
                font.pixelSize: 20
                color: "white"
                font.bold: true
            }
        }
        
        // Progress content
        Rectangle {
            id: progressContent
            Layout.fillWidth: true
            Layout.fillHeight: true
            color: lightColor
            
            ColumnLayout {
                anchors.fill: parent
                spacing: 10
                
                // Performance metrics
                Text {
                    text: "Performance Metrics"
                    font.pixelSize: 18
                    color: darkColor
                    Layout.margins: 10
                }
                
                // Average score
                Text {
                    text: "Average Score: " + (averageScore || "0")
                    font.pixelSize: 16
                    color: darkColor
                    Layout.margins: 10
                }
                
                // Total quizzes
                Text {
                    text: "Total Quizzes: " + (totalQuizzes || "0")
                    font.pixelSize: 16
                    color: darkColor
                    Layout.margins: 10
                }
                
                // Progress chart
                Rectangle {
                    id: progressChart
                    Layout.fillWidth: true
                    height: 200
                    color: "white"
                    
                    Text {
                        anchors.centerIn: parent
                        text: "Progress Chart Placeholder"
                        font.pixelSize: 16
                        color: darkColor
                    }
                }
                
                // Recommendations
                Text {
                    text: "Recommendations"
                    font.pixelSize: 18
                    color: darkColor
                    Layout.margins: 10
                }
                
                // Recommendation text
                Text {
                    text: recommendationText || "No recommendations yet."
                    font.pixelSize: 16
                    color: darkColor
                    Layout.margins: 10
                }
            }
        }
    }
}
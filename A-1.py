
│   ├── health_service.dart
│   ├── mood_service.dart
│   └── insight_serlib/
│
├── main.dart
├── screens/
│   ├── home_page.dart
│   ├── mood_page.dart
│   ├── smartwatch_page.dart
│   ├── insights_page.dart
│   └── dashboard_page.dart
│
├── models/
│   ├── mood.dart
│   └── health_data.dart
│
├── services/vice.dart
│
└── widgets/
    ├── mood_card.dart
    └── wellbeing_chart.dart

class HealthData {
  final int steps;
  final double sleepHours;
  final int heartRate;

  HealthData({
    required this.steps,
    required this.sleepHours,
    required this.heartRate,
  });
}

class MoodData {
  final String mood;
  final String note;

  MoodData({
    required this.mood,
    required this.note,
  });
}

import 'package:flutter/material.dart';

class MoodPage extends StatefulWidget {
  @override
  State<MoodPage> createState() => _MoodPageState();
}

class _MoodPageState extends State<MoodPage> {

  String selectedMood = "";

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text("Mood Check-In"),
      ),
      body: Column(
        children: [

          Text(
            "How are you feeling today?",
            style: TextStyle(fontSize: 22),
          ),

          Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            children: [

              IconButton(
                icon: Text("🙂", style: TextStyle(fontSize: 40)),
                onPressed: () {
                  setState(() {
                    selectedMood = "Happy";
                  });
                },
              ),

              IconButton(
                icon: Text("😐", style: TextStyle(fontSize: 40)),
                onPressed: () {
                  setState(() {
                    selectedMood = "Neutral";
                  });
                },
              ),

              IconButton(
                icon: Text("😔", style: TextStyle(fontSize: 40)),
                onPressed: () {
                  setState(() {
                    selectedMood = "Sad";
                  });
                },
              ),
            ],
          ),

          Text("Selected Mood: $selectedMood"),
        ],
      ),
    );
  }
}
5. Simulated Smartwatch Data

For a demo, use fake smartwatch data.

class HealthService {

  static Map<String, dynamic> getData() {

    return {
      "steps": 4500,
      "sleep": 4.5,
      "heartRate": 96,
    };
  }
}
6. AI Pattern Detection Logic

This is the core feature.

class InsightService {

  static String generateInsight(
      double sleep,
      String mood,
      int steps,
      int heartRate) {

    if (sleep < 5 &&
        mood == "Sad") {

      return "Your sleep and mood are both low. You may be experiencing stress or fatigue.";
    }

    if (heartRate > 95 &&
        sleep < 6) {

      return "High heart rate and poor sleep detected. Consider rest and hydration.";
    }

    if (steps < 3000 &&
        mood == "Sad") {

      return "Low activity and negative mood trend detected.";
    }

    return "Your wellbeing indicators appear stable.";
  }
}
7. Wellbeing Score Calculation
double calculateScore(
  double sleep,
  int steps,
  String mood,
) {

  double score = 100;

  if (sleep < 6) score -= 20;

  if (steps < 5000) score -= 20;

  if (mood == "Sad") score -= 30;

  return score;
}
8. Insights Page
Text(
  InsightService.generateInsight(
    4.5,
    "Sad",
    3000,
    98,
  ),
  style: TextStyle(
    fontSize: 18,
  ),
)

Output:

Your sleep and mood are both low.
You may be experiencing stress or fatigue.
9. Dashboard Graph

Add package:

fl_chart: ^0.68.0

Example:

LineChart(
  LineChartData(
    lineBarsData: [
      LineChartBarData(
        spots: [
          FlSpot(1, 7),
          FlSpot(2, 6),
          FlSpot(3, 5),
          FlSpot(4, 4),
        ],
      ),
    ],
  ),
)

This can display:

Sleep trend
Mood trend
Activity trend
Wellbeing score trend
10. Real Smartwatch Integration

Install:

health: ^11.0.0

Read health data:

import 'package:health/health.dart';

HealthFactory health = HealthFactory();

List<HealthDataPoint> data =
    await health.getHealthDataFromTypes(
      startDate,
      endDate,
      [
        HealthDataType.STEPS,
        HealthDataType.HEART_RATE,
        HealthDataType.SLEEP_ASLEEP,
      ],
    );

This connects to:

Apple Health
Google Fit
Smartwatch devices
11. Firebase Storage

Save user mood entries.

FirebaseFirestore.instance
.collection("moods")
.add({
  "mood": "Sad",
  "date": DateTime.now(),
});
12. Future AI Upgrade

Instead of simple IF statements, you can use an AI model:

Input:
- Sleep
- Steps
- Heart Rate
- Mood

Output:
- Wellbeing Score
- Risk Trend
- Recommendation

Models:

Random Forest
XGBoost
TensorFlow Lite
Gemini API
OpenAI API
Competition Version

For a school competition, build these 5 pages:

Home Page
Mood Check-In Page
Smartwatch Data Simulator
AI Insights Page
Dashboard Page

Use:

Flutter
Firebase
fl_chart
health package

This is enough to demonstrate the full PulseCare concept while keeping development manageable and impressive.

can I use python or HTML

Yes, you can use either Python or HTML/CSS/JavaScript, depending on what you're building.

Option 1: Python (Best for AI Features)

If your main goal is the AI and health analysis, Python is excellent.

Technologies
Frontend: HTML, CSS, JavaScript
Backend: Python with Flask or Django
Database: SQLite or Firebase
Charts: Chart.js
AI Logic: Python
Example Pattern Detection in Python
def generate_insight(sleep, mood, steps, heart_rate):

    if sleep < 5 and mood == "Sad":
        return "Low sleep and low mood detected. Possible stress or fatigue."

    elif heart_rate > 95 and sleep < 6:
        return "High heart rate with poor sleep detected."

    elif steps < 3000 and mood == "Sad":
        return "Low activity and negative mood trend detected."

    return "Your wellbeing indicators appear stable."


print(generate_insight(4.5, "Sad", 2500, 98))

Output:

Low sleep and low mood detected. Possible stress or fatigue.
Option 2: HTML, CSS & JavaScript (Easiest for School Projects)

You can build the entire prototype as a website.

Pages
Home
Mood Check-In
Smartwatch Simulator
Insights
Dashboard
Example Mood Form
<h2>How are you feeling today?</h2>

<button onclick="checkMood('Happy')">🙂</button>
<button onclick="checkMood('Neutral')">😐</button>
<button onclick="checkMood('Sad')">😔</button>

<p id="result"></p>

<script>
function checkMood(mood){
    document.getElementById("result").innerHTML =
        "Mood Selected: " + mood;
}
</script>
Option 3: Python + HTML (Recommended)

This is what many real projects use:

PulseCare
│
├── HTML
├── CSS
├── JavaScript
│
├── Python (Flask)
│
├── AI Logic
├── Mood Tracking
├── Wellbeing Scoring
└── Dashboard
Why this is best
HTML creates the pages.
CSS makes them attractive.
JavaScript adds interactivity.
Python handles the AI wellness analysis.

For a school competition, I would recommend Python (Flask) + HTML/CSS/JavaScript because it's easier than Flutter, demonstrates AI concepts clearly, and can be completed much faster while still looking professional.
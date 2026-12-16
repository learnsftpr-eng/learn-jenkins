from datetime import datetime

from flask import Flask, render_template

app = Flask(__name__)

TOPICS = [
    {
        "icon": "🖥️",
        "name": "EC2",
        "description": "Launch and manage virtual servers in the cloud.",
    },
    {
        "icon": "🌐",
        "name": "VPC & Networking",
        "description": "Subnets, security groups, and routing for your servers.",
    },
    {
        "icon": "🔐",
        "name": "IAM",
        "description": "Control who can access your AWS resources securely.",
    },
    {
        "icon": "📦",
        "name": "S3",
        "description": "Store and serve files with scalable object storage.",
    },
    {
        "icon": "⚖️",
        "name": "Load Balancing",
        "description": "Distribute traffic across servers with ELB.",
    },
    {
        "icon": "📈",
        "name": "CloudWatch",
        "description": "Monitor logs, metrics, and server health.",
    },
]

STEPS = [
    "Create an AWS account and set up IAM users",
    "Launch an EC2 instance and connect via SSH",
    "Install Python, Flask, and Gunicorn on the server",
    "Configure security groups to allow web traffic",
    "Set up Nginx as a reverse proxy in front of Gunicorn",
    "Monitor your app with CloudWatch",
]


@app.route("/")
def welcome():
    return render_template(
        "welcome.html",
        topics=TOPICS,
        steps=STEPS,
        year=datetime.now().year,
    )


@app.route("/dashboard")
def dashboard():
    return render_template(
        "welcome.html",
        topics=TOPICS,
        steps=STEPS,
        year=datetime.now().year,
    )


@app.route("/home")
def home():
    return render_template(
        "welcome.html",
        topics=TOPICS,
        steps=STEPS,
        year=datetime.now().year,
    )


def main():
    app.run(debug=True, port=5000)


# if __name__ == "__main__":
#     main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

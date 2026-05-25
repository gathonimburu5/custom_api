module.exports = {
    apps: [
        {
            name: "custom-sample-api",
            cwd: "C:/Users/PAUL/Desktop/pythonApplications/custom_api",
            script: "main.py",
            args: "applications.app:app --host 0.0.0.0 --port 8040",
            interpreter: "C:/Users/PAUL/Desktop/pythonApplications/custom_api/.venv/Scripts/python.exe",
            watch: false,
            autostart: true,
            env: {
                FLASK_ENV: "development",
                FLASK_DEBUG: "1",
                PORT: 8040
            }
        }
    ]
}
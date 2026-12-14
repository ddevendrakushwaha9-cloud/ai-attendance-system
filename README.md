# SnapClass

**SnapClass** is an AI-powered classroom attendance application built with Python and Streamlit. It uses face recognition for photo-based attendance and optional voice recognition for audio-based attendance.

## Live Demo

Try the deployed application: [SnapClass - Making Attendance faster using AI](https://ai-attendance-snap.streamlit.app/)

## Features

- Separate student and teacher portals
- Teacher registration and login
- Student registration with face enrollment
- Optional voice-profile enrollment
- Attendance using classroom photos
- Optional attendance using recorded classroom audio
- Subject and section management
- Subject-code and QR-based student enrollment
- Attendance summaries and historical attendance records
- Supabase-backed storage

## Technology

- **Frontend:** Streamlit
- **Database:** Supabase
- **Face recognition:** `dlib`, `face_recognition_models`, and scikit-learn
- **Voice recognition:** Resemblyzer, Librosa, and PyTorch
- **Security:** bcrypt
- **Utilities:** NumPy, Pandas, Segno, and Pillow

## Project Structure

```text
SNAPCLASS/
├── app.py
├── requirements.txt
├── README.md
└── src/
    ├── components/       # Streamlit dialogs and reusable UI components
    ├── database/         # Supabase connection and data operations
    ├── pipelines/        # Face and voice recognition logic
    ├── screens/          # Student, teacher, and home screens
    └── ui/               # Shared layout components
```

## Requirements

- Python 3.10 or newer
- A Supabase project
- A webcam and microphone for recognition features
- Internet access for the deployed dependencies and Supabase

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/ddevendrakushwaha9-cloud/ai-attendance-system.git
cd ai-attendance-system
```

### 2. Create a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows (Command Prompt):

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, voice recognition support may require the package installed in the requirements file to be installed without dependencies after the initial setup:

```bash
pip install --no-deps resemblyzer
```

## Supabase Configuration

Create `.streamlit/secrets.toml` in the project root and add your Supabase credentials:

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-anon-key"
```

The application uses the following tables:

| Table | Purpose |
|---|---|
| `teachers` | Teacher accounts and credentials |
| `students` | Student details and biometric embeddings |
| `subjects` | Subjects and their teacher owners |
| `subject_students` | Student enrollment in subjects |
| `attendance_logs` | Recorded attendance entries |

Configure the tables, relationships, and Row Level Security policies in Supabase before running the application. Keep the service-role key private and do not place it in this file.

## Run the Application

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## Usage

1. Open the application and register or log in as a teacher.
2. Create a subject and copy or share its subject code.
3. Register as a student and upload a clear, front-facing photo.
4. Optionally enroll a voice profile.
5. Join or enroll the student in a subject.
6. Take face attendance from classroom photos.
7. If enabled, take voice attendance from recorded audio.
8. Review attendance summaries and historical records.

## Data and Privacy

Facial and voice embeddings are biometric information. Use them only with appropriate consent and according to applicable privacy laws. Protect Supabase credentials, enable suitable database policies, restrict public access, and limit retained enrollment data to what the application requires.

## Contributing

Contributions are welcome. Before submitting changes:

1. Create a focused branch.
2. Keep secrets and generated files out of the commit.
3. Test the affected face, voice, database, and UI flows locally.
4. Open a pull request with a clear summary and testing information.

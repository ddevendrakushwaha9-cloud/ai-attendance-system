# Smart AI Attendance

Smart AI Attendance (SnapClass) is a Streamlit-based classroom attendance application that uses facial recognition and optional voice recognition to identify students and record attendance.

## Live Demo

[SnapClass - Making Attendance faster using AI](https://ai-attendance-snap.streamlit.app/)

## Features

- Separate student and teacher portals
- Face-based student login and registration
- Optional voice-profile enrollment
- Face recognition attendance from classroom photos
- Voice recognition attendance from recorded classroom audio
- Subject creation and subject-code enrollment
- Shareable subject join links and QR codes
- Attendance summaries and historical teacher records
- Supabase-backed data storage

## Tech Stack

- Python and Streamlit
- Supabase
- dlib and face embeddings
- scikit-learn
- Resemblyzer and Librosa
- NumPy and Pandas
- bcrypt
- Segno and Pillow

## Project Structure

```text
SNAPCLASS/
├── app.py
├── requirements.txt
└── src/
    ├── components/       # Streamlit dialogs and UI components
    ├── database/         # Supabase configuration and database operations
    ├── pipelines/        # Face and voice recognition pipelines
    ├── screens/          # Home, student, and teacher screens
    └── ui/               # Shared layout and styling
```

## Prerequisites

- Python 3.10 or newer
- A Supabase project
- A working webcam and microphone for browser-based recognition
- Visual C++ Build Tools may be required for local face-recognition dependencies

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/smart-ai-attendance.git
cd smart-ai-attendance
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Supabase Configuration

Create `.streamlit/secrets.toml` in the project root:

```toml
SUPABASE_URL = "your-supabase-project-url"
SUPABASE_KEY = "your-supabase-anon-key"
```

The application expects Supabase tables for:

- `teachers`
- `students`
- `subjects`
- `subject_students`
- `attendance_logs`

The student face and voice embeddings, subject associations, and attendance records should be stored in columns compatible with the operations in `src/database/db.py`.

## Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit.

## Usage

1. Register or log in as a teacher.
2. Create a subject and share its subject code or QR-enabled join link.
3. Register as a student using a clear, front-facing photo.
4. Optionally record a voice sample during registration.
5. Enroll the student in a subject.
6. Take face attendance by uploading classroom photos or take voice attendance from recorded audio.
7. Review attendance summaries and historical records.

## Data and Privacy

Facial and voice embeddings are biometric information. Secure the Supabase project, restrict access with appropriate Row Level Security policies, obtain consent before enrollment, and comply with applicable privacy regulations.

## License

Add a license file if you intend to distribute this project.

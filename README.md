# 🌍 Global Earthquake & Tsunami Analysis Dashboard

An interactive **Streamlit dashboard** for exploring **global earthquake and tsunami events** with dynamic filters, dark-themed transparent visualizations, and comparative statistical analysis.

---

## 🚀 Features

- 🔍 **Event Filtering**
  - Earthquakes only
  - Tsunamis only
  - All events combined

- 🎨 **Custom Visualization Colors**
  - Separate color selectors for earthquakes and tsunamis
  - Transparent plots with black background
  - White-font optimized for dark mode

- 📊 **Analytics & Visualizations**
  - Magnitude distribution
  - Depth distribution
  - Tsunami vs earthquake comparison
  - Correlation heatmap across numerical features

- 🌑 **Dark UI Design**
  - Black background graphs
  - High-contrast, readable visuals

---

## 🧠 Data Interpretation Note

Tsunamis are **not independent seismic events**.  
They are earthquakes that **triggered a tsunami**.

- `magnitude` → earthquake magnitude
- `depth` → earthquake depth
- `tsunami` → `1` if the earthquake generated a tsunami

This dashboard follows **scientifically accurate** seismic interpretations.

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- NumPy

---

## 📂 Project Structure

.
├── app.py
├── Global Earthquake-Tsunami.ipynb
├── requirements.txt
└── README.md

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone 'https://github.com/Yash-Shivankar/Streamlit---Global-Earthquake-Tsunami-Analysis.git'
cd Streamlit---Global-Earthquake-Tsunami-Analysis
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

macOS / Linux

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. ▶️ Run the Application

```bash
streamlit run app.py
``
```

Open in browser:

```bash
http://localhost:8501
```

### 📌 Future Enhancements

- 🌊 Tsunami risk indicators

- 🗺️ Geographic mapping

- 📈 Log-scale depth analysis

- 📊 Statistical annotations

- 📤 Data export options

### 📜 License

    MIT License

### 👤 Author

    Yash
    Software Developer | Data Visualization & Analytics

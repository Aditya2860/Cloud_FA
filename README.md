# IndusTech — An Industrial Ecosystem 🌐🏭

**IndusTech** is a web-based industrial ecosystem platform that connects industries, suppliers, service providers, and job seekers in a unified digital environment. The platform enables companies to showcase capabilities, trade industrial goods/services, recruit talent, and collaborate within a centralized industrial network.

## 🎯 Project Objective

**IndusTech** aims to create a complete digital industrial ecosystem integrating:
- Industrial networking
- B2B trade & supplier discovery
- Workforce recruitment
- Industry collaboration

...into a single unified platform.

## 🚀 Core Modules

### 🏭 Industry Ecosystem
- **Company & industry profiles**
- **Industrial services showcase**
- **Capability listings**
- **Industry networking**

### 🔄 B2B Trade Marketplace
The B2B Trade section enables industries to buy, sell, and exchange industrial products and services within the ecosystem.

**Key Capabilities:**
- Post product/service listings
- Discover suppliers & buyers
- Industrial trade connections
- B2B collaboration opportunities

### 💼 Jobs Portal
A dedicated industrial hiring system connecting employers and skilled professionals.

**Industries can:**
- Post job openings
- Manage listings
- View applicants

**Job seekers can:**
- Browse industrial jobs
- View company profiles
- Apply to positions


> This transforms IndusTech into a digital industrial marketplace, not just a directory.

### 🤝 Industrial Collaboration
- Partner discovery
- Supplier connections
- Service collaboration
- Industrial networking

---

## 🛠️ Tech Stack

### Frontend
- **Structure**: HTML5
- **Styling**: Premium Custom CSS (modern design system, glassmorphism)
- **Icons**: FontAwesome 6+

### Backend
- **Framework**: Python (Flask)
- **Auth**: Custom Session-based & OAuth (Google)

### Database
- **Type**: NoSQL (MongoDB)
- **ORM/ODM**: MongoEngine

---

## ✨ Key Features & UX

### 💎 Premium Design System
IndusTech features a state-of-the-art visual identity, including:
- **Glassmorphism**: Sophisticated backdrop blurs and soft translucency.
- **Responsive Modals**: Highly detailed forms for profile and job management with vertical-scroll handling for all screens.
- **Dynamic Interactions**: Smooth transitions, hover micro-animations, and intuitive feedback loops.

### 🔍 Advanced Search & Filtering
- **B2B Trade**: Filter by quantity, price sorting, and date.
- **Job Portal**: Deep filtering by city, job category, shift type, and salary range.

### 🔐 Intelligent Auth States
- The platform dynamically adapts its Call-to-Action (CTA) sections based on user authentication, hiding registration banners for already logged-in users to maintain a clean interface.

---

## 📂 Project Structure

```bash
IndusTech---An-Industrial-Ecosystem
│
├── static/            # Premium CSS, JS components, asset uploads
├── templates/         # Jinja2 HTML templates (Profile, Jobs, B2B, Auth)
│
├── app.py             # Main Flask application logic & routes
├── config.py          # App configuration
├── database.py        # MongoDB initialization
├── models.py          # ODM models (Worker, Company, JobPost, SellItem)
├── requirements.txt   # Project dependencies
└── README.md
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Kunal171205/IndusTech---An-Industrial-Ecosystem.git
   cd IndusTech---An-Industrial-Ecosystem
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Configuration**
   Ensure you have a MongoDB instance running and update the URI in `config.py` if necessary.

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the platform**
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🔮 Future Roadmap

- [ ] AI-based supplier & job recommendations using industrial behavioral data.
- [ ] Real-time industrial messaging & negotiation system.
- [ ] Smart quotation and automatic resume generation.
- [ ] Company analytics dashboard for post engagement.

---

## 👨💻 Author

**Kunal Biradar**
*Final Year Project — IndusTech Industrial Ecosystem*

GitHub: [https://github.com/Kunal171205](https://github.com/Kunal171205)

## 📜 License

Developed for academic and educational purposes.

import streamlit as st

# ==========================================
# 1. UI SETUP
# ==========================================
st.set_page_config(page_title="SpecGenius - Expert System", layout="centered")
st.title("💻 SpecGenius: Laptop Recommender")
st.write("This expert system utilizes Forward-Chaining reasoning to recommend the most suitable laptop specifications based on your academic field and budget constraints.")
st.markdown("---")

# ==========================================
# 2. USER INPUTS & 'WHY' BUTTONS
# ==========================================
st.header("Step 1: Academic Information")
program = st.selectbox("Select your Academic Program:", 
                       ["-- Please Select --", 
                        "Law", "Public Management", "Applied History",
                        "Accounting", "Finance", "Industrial Statistics",
                        "Business Administration", "Tourism", "Human Resource Management",
                        "Computer Science", "Information Technology", "Software Engineering",
                        "Cybersecurity", "Master of Science (ICT)",
                        "Data Science", "Artificial Intelligence",
                        "Multimedia", "Media Technology", "Communication",
                        "Game Development", "3D Animation",
                        "Architecture", "Civil Engineering",
                        "Mechanical Engineering",
                        "Medicine", "Nursing"])

if st.button("WHY: Why do we ask for your Academic Program?"):
    st.info("WHY: The system needs to know your program to apply 'OR' logic. This helps deduce your primary Software Workload (Intermediate Hypothesis) for your studies.")

st.header("Step 2: Financial Budget")
budget = st.selectbox("Select your Budget Tier:", 
                      ["-- Please Select --", 
                       "Low (Below RM2000)", 
                       "Medium (RM2000 - RM3500)", 
                       "Premium (Above RM3500)"])

if st.button("WHY: Why do we ask for your Budget?"):
    st.info("WHY: The system combines your predicted software workload with this budget tier using 'AND' logic. This ensures the recommended hardware does not exceed your financial capacity.")

st.markdown("---")

# ==========================================
# 3. INFERENCE ENGINE (KNOWLEDGE BASE)
# ==========================================
if st.button("Generate Hardware Recommendation"):
    if program == "-- Please Select --" or budget == "-- Please Select --":
        st.warning("Please select both your Academic Program and Budget tier to proceed.")
    else:
        workload = ""
        software = ""
        rule_1 = ""
        
        # PHASE 1: Program -> Software Workload (Rules 1 - 11)
        if program in ["Law", "Public Management", "Applied History"]:
            workload = "Basic/General Workload"
            software = "Microsoft 365, Legal Databases, Web Browsers"
            rule_1 = "Rule 1"
        elif program in ["Accounting", "Finance", "Industrial Statistics"]:
            workload = "Statistical Analysis"
            software = "IBM SPSS, AMOS, Advanced Excel"
            rule_1 = "Rule 2"
        elif program in ["Business Administration", "Tourism", "Human Resource Management"]:
            workload = "Basic/General Workload"
            software = "Microsoft 365, NVivo"
            rule_1 = "Rule 3"
        elif program in ["Computer Science", "Information Technology", "Software Engineering"]:
            workload = "Programming"
            software = "Visual Studio, Eclipse, Docker"
            rule_1 = "Rule 4"
        elif program in ["Cybersecurity", "Master of Science (ICT)"]:
            workload = "Advanced Virtualization"
            software = "Kali Linux, VMware, Wireshark, Metasploit"
            rule_1 = "Rule 5"
        elif program in ["Data Science", "Artificial Intelligence"]:
            workload = "Machine Learning"
            software = "PyTorch, Local LLMs, Python IDEs"
            rule_1 = "Rule 6"
        elif program in ["Multimedia", "Media Technology", "Communication"]:
            workload = "Digital Content Creation"
            software = "Adobe Creative Cloud (Premiere Pro, Photoshop)"
            rule_1 = "Rule 7"
        elif program in ["Game Development", "3D Animation"]:
            workload = "Real-Time 3D Rendering"
            software = "Unreal Engine 5, Unity, Blender"
            rule_1 = "Rule 8"
        elif program in ["Architecture", "Civil Engineering"]:
            workload = "3D CAD & BIM"
            software = "AutoCAD 2026, Autodesk Revit, Civil 3D"
            rule_1 = "Rule 9"
        elif program in ["Mechanical Engineering"]:
            workload = "3D CAD & Simulation"
            software = "AutoCAD 2026, SolidWorks, MATLAB"
            rule_1 = "Rule 10"
        elif program in ["Medicine", "Nursing"]:
            workload = "Basic/General Workload"
            software = "3D Anatomy Rendering, EHR Simulators"
            rule_1 = "Rule 11"

        # PHASE 2: Workload + Budget -> Hardware Conclusion
        cpu, ram, storage, gpu = "", "", "", ""
        rule_2 = ""
        warning_msg = []
        
        # Rule 45: Rejection Rule for Unreal Engine on Low Budget
        if workload == "Real-Time 3D Rendering" and budget == "Low (Below RM2000)":
            st.error("🚨 ABORT RECOMMENDATION (Rule 45): Hardware is fundamentally incompatible for Unreal Engine 5 on a low budget. Shader compilation will crash. Please utilize university computer labs.")
            st.stop()

        # Rules for Basic/General Workload (Rule 13-15)
        if workload == "Basic/General Workload":
            if "Low" in budget:
                cpu, ram, storage, gpu = "Core i3/Ryzen 3", "8GB", "256GB-512GB SSD", "Integrated"
                rule_2 = "Rule 13"
            elif "Medium" in budget:
                cpu, ram, storage, gpu = "Core i5/Ryzen 5", "16GB", "512GB SSD", "Integrated"
                rule_2 = "Rule 14"
            else:
                cpu, ram, storage, gpu = "Core Ultra 5/Snapdragon X Elite", "16GB", "1TB SSD", "NPU: 40 TOPS"
                rule_2 = "Rule 15"

        # Rules for Statistical Analysis (Rule 16-18)
        elif workload == "Statistical Analysis":
            if "Low" in budget:
                cpu, ram, storage, gpu = "Core i5/Ryzen 5", "8GB", "512GB SSD", "Integrated"
                rule_2 = "Rule 16"
            elif "Medium" in budget:
                cpu, ram, storage, gpu = "Core i5/Ryzen 5", "16GB", "512GB SSD", "Integrated"
                rule_2 = "Rule 17"
            else:
                cpu, ram, storage, gpu = "Core Ultra 7/Ryzen 7", "32GB", "1TB SSD", "Integrated/Entry Dedicated"
                rule_2 = "Rule 18"

        # Rules for Programming (Rule 19-21)
        elif workload == "Programming":
            if "Low" in budget:
                cpu, ram, storage, gpu = "Ryzen 5/Core i5", "16GB", "512GB SSD", "Integrated"
                rule_2 = "Rule 19"
            elif "Medium" in budget:
                cpu, ram, storage, gpu = "Core i7/Ryzen 7", "16GB", "512GB-1TB SSD", "Entry Dedicated (RTX 2050)"
                rule_2 = "Rule 20"
            else:
                cpu, ram, storage, gpu = "Core Ultra 7/Ryzen 9", "32GB", "1TB SSD", "RTX 3050/4050"
                rule_2 = "Rule 21"

        # Rules for Advanced Virtualization (Rule 22-24)
        elif workload == "Advanced Virtualization":
            if "Low" in budget:
                cpu, ram, storage, gpu = "Ryzen 5", "16GB (Strict)", "512GB SSD", "Integrated"
                rule_2 = "Rule 22"
            elif "Medium" in budget:
                cpu, ram, storage, gpu = "Core i7 (H-Series)", "16GB-32GB", "1TB SSD", "Integrated"
                rule_2 = "Rule 23"
            else:
                cpu, ram, storage, gpu = "Core i9/Ryzen 9", "32GB-64GB", "1TB-2TB SSD", "Dedicated RTX"
                rule_2 = "Rule 24"

        # Rules for Digital Content Creation (Rule 25-27)
        elif workload == "Digital Content Creation":
            if "Low" in budget:
                cpu, ram, storage, gpu = "Ryzen 5/Core i5", "16GB", "512GB SSD", "High-End Integrated (Radeon 680M)"
                rule_2 = "Rule 25"
                warning_msg.append("Rule 44: Purchase an external USB 3.0 HDD for large video file archiving.")
            elif "Medium" in budget:
                cpu, ram, storage, gpu = "Core i5/i7 (H-Series)", "16GB", "512GB SSD", "Dedicated RTX 3050 (100% sRGB Display)"
                rule_2 = "Rule 26"
            else:
                cpu, ram, storage, gpu = "Core Ultra 7/Apple M3 Pro", "32GB", "1TB SSD", "RTX 4060 (DCI-P3 OLED Display)"
                rule_2 = "Rule 27"

        # Rules for 3D CAD & BIM / Simulation (Rule 28-30)
        elif "3D CAD" in workload:
            if "Low" in budget:
                cpu, ram, storage, gpu = "Core i5 (H-Series)", "16GB", "512GB SSD", "Entry Dedicated (GTX 1650/RTX 2050)"
                rule_2 = "Rule 28"
            elif "Medium" in budget:
                cpu, ram, storage, gpu = "Core i7", "16GB-32GB", "512GB SSD", "Dedicated RTX 3050/4050"
                rule_2 = "Rule 29"
            else:
                cpu, ram, storage, gpu = "Core i9/Ryzen 9", "32GB-64GB", "1TB SSD", "Dedicated RTX 4070"
                rule_2 = "Rule 30"
            warning_msg.append("Rule 46: Prioritize high single-core clock speed (> 2.5 GHz Base) over total core count.")

        # Rules for Machine Learning (Rule 31-32)
        elif workload == "Machine Learning":
            if "Premium" in budget:
                cpu, ram, storage, gpu = "Core Ultra 9", "32GB-64GB", "2TB SSD", "Dedicated RTX 4070/4080 (12GB+ VRAM)"
                rule_2 = "Rule 32"
            else:
                cpu, ram, storage, gpu = "Ryzen 7/Core i7", "16GB", "1TB SSD", "RTX 4050 (6GB VRAM)"
                rule_2 = "Rule 31"
            warning_msg.append("Rule 38: GPU VRAM MUST be >=12GB if utilizing Local LLMs to prevent out-of-memory errors.")

        # Rules for Real-Time 3D Rendering (Rule 33)
        elif workload == "Real-Time 3D Rendering":
            cpu, ram, storage, gpu = "Core i9 HX/Ryzen 9", "32GB-64GB", "1TB-2TB SSD", "Dedicated RTX 4070+ (Min 12GB VRAM)"
            rule_2 = "Rule 33"
            warning_msg.append("Rule 37: System RAM MUST be >=32GB for optimal viewport stability in Unreal Engine 5.")

        # Expert Heuristics & Warnings (Rule 34-48)
        if "8GB" in ram and "Low" in budget:
            warning_msg.append("Rule 47: Ensure laptop has an upgradable SO-DIMM slot. Avoid models with 8GB soldered RAM.")
        warning_msg.append("Rule 48: STRICTLY REJECT Mechanical Hard Disk Drives (HDD). NVMe SSD is mandatory.")

        # ==========================================
        # 4. RESULTS DISPLAY & 'HOW' FUNCTION
        # ==========================================
        st.success("✅ Analysis Complete! Here is your hardware recommendation.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**Assumed Software Workload:**\n{workload}")
        with col2:
            st.info(f"**Primary Software Examples:**\n{software}")

        st.subheader("💻 Recommended Minimum Specifications:")
        st.write(f"**Processor (CPU):** {cpu}")
        st.write(f"**Memory (RAM):** {ram}")
        st.write(f"**Storage:** {storage}")
        st.write(f"**Graphics (GPU):** {gpu}")
        
        if warning_msg:
            st.warning("⚠️ Expert Notes (Heuristics):")
            for msg in warning_msg:
                st.write(f"- {msg}")
        
        st.markdown("---")
        
        with st.expander("HOW: How did the SpecGenius system reach this conclusion? (Click to view logic)"):
            st.write(f"**Step 1 (Software Detection):** You selected the program **{program}**. Using a Forward-Chaining strategy (**{rule_1}**), the system gathered evidence and deduced that your primary tasks will involve **{workload}**.")
            st.write(f"**Step 2 (Hardware Matching):** You set a budget of **{budget}**. Based on **{rule_2}**, the system applied 'AND' logic (Workload + Budget) to match you with the precise technical specifications, preventing both over-specification and under-specification.")
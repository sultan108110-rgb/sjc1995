import streamlit as st
import pandas as pd
import sqlite3

# إعدادات الصفحة المتقدمة
st.set_page_config(
    page_title="نظام إدارة وتوزيع الأعمال الذكي",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تطبيق حزمة تنسيقات CSS مخصصة لإضفاء الفخامة والترتيب على الواجهة
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&display=swap');
    
    * {
        font-family: 'Tajawal', sans-serif !important;
    }
    
    /* خلفية وتنسيق عام للبطاقات */
    .stApp {
        background-color: #f8fafc;
    }
    
    /* تنسيق العناوين الكبيرة */
    h1, h2, h3 {
        color: #1e3a8a !important;
        font-weight: 700 !important;
        text-align: right;
    }
    
    /* تصميم الصناديق والبطاقات المخصصة */
    .main-card {
        background: white;
        padding: 25px;
        border-radius: 16px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        margin-bottom: 20px;
        border-right: 5px solid #3b82f6;
    }
    
    /* فخامة الأزرار */
    .stButton>button {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%) !important;
        color: white !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-weight: bold !important;
        border: none !important;
        transition: all 0.3s ease !important;
        width: 100%;
    }
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4) !important;
    }
    
    /* تنسيق الجداول لتظهر بشكل مرتب ونظيف */
    .stDataFrame {
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05) !important;
    }
    
    /* تعديل التبويبات (Tabs) لتصبح فخمة */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: #e2e8f0;
        padding: 8px;
        border-radius: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        background-color: transparent !important;
        color: #475569 !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1e3a8a !important;
        color: white !important;
    }
    
    /* تنسيق حقول الإدخال */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div {
        border-radius: 8px !important;
        border: 1px solid #cbd5e1 !important;
    }
    </style>
""", unsafe_allow_html=True)

# الاتصال بقاعدة البيانات وإنشاء الجداول تلقائياً
conn = sqlite3.connect("tasks_sys.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER,
    title TEXT,
    inputs TEXT,
    status TEXT,
    results TEXT,
    FOREIGN KEY(employee_id) REFERENCES users(id)
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS productivity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER,
    period TEXT,
    rate REAL,
    notes TEXT,
    FOREIGN KEY(employee_id) REFERENCES users(id)
)''')
conn.commit()

# الحسابات الافتراضية
cursor.execute("SELECT COUNT(*) FROM users")
if cursor.fetchone()[0] == 0:
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'مسؤول')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('ahmed', '123', 'موظف')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('salim', '123', 'موظف')")
    conn.commit()

def login_user(username, password):
    cursor.execute("SELECT id, username, role FROM users WHERE username=? AND password=?", (username, password))
    return cursor.fetchone()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.username = ""
    st.session_state.role = ""

# واجهة تسجيل الدخول المحدثة والفخمة
if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("""
            <div style='text-align: center; padding: 20px;'>
                <h2 style='color: #1e3a8a; margin-bottom: 5px;'>مرحباً بك في النظام الذكي</h2>
                <p style='color: #64748b;'>يرجى إدخال بيانات الاعتماد للوصول إلى لوحة التحكم</p>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("👤 اسم المستخدم")
            password = st.text_input("🔒 كلمة المرور", type="password")
            submit = st.form_submit_button("تسجيل الدخول الآمن")
            if submit:
                user = login_user(username, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user[0]
                    st.session_state.username = user[1]
                    st.session_state.role = user[2]
                    st.rerun()
                else:
                    st.error("بيانات الدخول غير صحيحة، يرجى التحقق.")
else:
    # القائمة الجانبية المنسقة
    st.sidebar.markdown(f"### 👤 مرحباً، **{st.session_state.username}**")
    st.sidebar.markdown(f"ระดับ صلاحية: ` {st.session_state.role} `")
    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 تسجيل الخروج"):
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = ""
        st.session_state.role = ""
        st.rerun()

    # --- واجهة المسؤول الفخمة ---
    if st.session_state.role == "مسؤول":
        st.markdown("<h1 style='color: #1e3a8a;'>💼 الإدارة العامة للعمليات والإنتاجية</h1>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748b;'>تابع وزّع الأعمال، وراقب معدلات أداء الموظفين من لوحة تحكم واحدة مرتبة.</p>", unsafe_allow_html=True)
        
        tab1, tab2, tab3, tab4 = st.tabs(["➕ إسناد وتوزيع المهام", "📊 جدول الأعمال والنتائج", "📈 رصد وتتبع الإنتاجية", "👥 إدارة شؤون الموظفين"])
        
        with tab1:
            st.markdown("<div class='main-card'>", unsafe_allow_html=True)
            st.subheader("إسناد مهمة جديدة")
            employees = pd.read_sql_query("SELECT id, username FROM users WHERE role='موظف'", conn)
            if not employees.empty:
                emp_options = {row['username']: row['id'] for index, row in employees.iterrows()}
                selected_emp = st.selectbox("اختر الموظف المسؤول:", list(emp_options.keys()), key="task_emp")
                task_title = st.text_input("عنوان العمل / المهمة:")
                task_inputs = st.text_area("المعطيات، البيانات والتوجيهات الموفرة للموظف:")
                if st.button("إرسال المهمة فوراً"):
                    if task_title and task_inputs:
                        cursor.execute("INSERT INTO tasks (employee_id, title, inputs, status, results) VALUES (?, ?, ?, 'قيد الانتظار', '')", 
                                       (emp_options[selected_emp], task_title, task_inputs))
                        conn.commit()
                        st.success(f"🚀 تم إرسال العمل بنجاح إلى الموظف: {selected_emp}")
                    else:
                        st.warning("الرجاء تعبئة كافة الحقول المطلوبة.")
            st.markdown("</div>", unsafe_allow_html=True)

        with tab2:
            st.subheader("لوحة مراجعة الأعمال والنتائج")
            query = """
            SELECT tasks.id as 'رقم المهمة', users.username as 'الموظف', tasks.title as 'المهمة', 
            tasks.inputs as 'المعطيات الموردة', tasks.status as 'الحالة الحالية', tasks.results as 'النتائج والتقييم'
            FROM tasks JOIN users ON tasks.employee_id = users.id
            """
            tasks_df = pd.read_sql_query(query, conn)
            if not tasks_df.empty:
                st.dataframe(tasks_df, use_container_width=True)
                st.markdown("<div class='main-card'>", unsafe_allow_html=True)
                st.markdown("#### 📝 تحديث حالة عمل وإدخال النتيجة المعتمدة")
                task_to_edit = st.selectbox("اختر رقم المهمة (ID):", tasks_df['رقم المهمة'].tolist())
                current_task = tasks_df[tasks_df['رقم المهمة'] == task_to_edit].iloc[0]
                
                col1, col2 = st.columns(2)
                with col1:
                    new_status = st.selectbox("الحالة الجديدة:", ["قيد الانتظار", "قيد التنفيذ", "مكتمل", "معلق"], index=["قيد الانتظار", "قيد التنفيذ", "مكتمل", "معلق"].index(current_task['الحالة الحالية']))
                with col2:
                    new_results = st.text_area("صياغة نتائج العمل المعتمدة والملاحظات التقييمية:", value=current_task['النتائج والتقييم'])
                
                if st.button("اعتماد وحفظ التعديلات"):
                    cursor.execute("UPDATE tasks SET status=?, results=? WHERE id=?", (new_status, new_results, task_to_edit))
                    conn.commit()
                    st.success("تم التحديث والحفظ بنجاح في النظام.")
                    st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("لا توجد أعمال مسجلة في الأرشيف حالياً.")

        with tab3:
            st.markdown("<div class='main-card'>", unsafe_allow_html=True)
            st.subheader("تقييم ورصد معدلات الإنتاجية الدورية")
            employees = pd.read_sql_query("SELECT id, username FROM users WHERE role='موظف'", conn)
            if not employees.empty:
                emp_options_prod = {row['username']: row['id'] for index, row in employees.iterrows()}
                col1, col2, col3 = st.columns(3)
                with col1:
                    prod_emp = st.selectbox("اسم الموظف المقيّم:", list(emp_options_prod.keys()), key="prod_emp")
                with col2:
                    prod_period = st.text_input("الفترة المرصودة (مثال: يونيو 2026):")
                with col3:
                    prod_rate = st.number_input("معدل الكفاءة والإنتاج الكلي (%):", min_value=0.0, max_value=100.0, value=90.0, step=5.0)
                prod_notes = st.text_area("تقرير ملخص الأداء والتوصيات العامة للموظف:")
                if st.button("حفظ وتقييد تقرير الإنتاجية"):
                    if prod_period:
                        cursor.execute("INSERT INTO productivity (employee_id, period, rate, notes) VALUES (?, ?, ?, ?)",
                                       (emp_options_prod[prod_emp], prod_period, prod_rate, prod_notes))
                        conn.commit()
                        st.success(f"📈 تم تثبيت تقرير الإنتاجية لـ {prod_emp} بنجاح.")
                    else:
                        st.error("يرجى تحديد الفترة الزمنية أولاً.")
            st.markdown("</div>", unsafe_allow_html=True)
            
            st.subheader("📋 أرشيف تقارير الإنتاجية العام")
            prod_query = "SELECT productivity.id as 'رقم التقرير', users.username as 'الموظف', productivity.period as 'الفترة الزمنية', productivity.rate as 'معدل الإنتاج (%)', productivity.notes as 'ملخص تقييم الإدارة' FROM productivity JOIN users ON productivity.employee_id = users.id"
            prod_df = pd.read_sql_query(prod_query, conn)
            if not prod_df.empty:
                st.dataframe(prod_df, use_container_width=True)

        with tab4:
            st.markdown("<div class='main-card'>", unsafe_allow_html=True)
            st.subheader("إضافة حساب موظف جديد")
            new_user = st.text_input("👤 اسم المستخدم المقترح (بالإنجليزي):")
            new_pass = st.text_input("🔒 كلمة المرور السرية للحساب:", type="password")
            if st.button("تفعيل وإنشاء الحساب للموظف"):
                if new_user and new_pass:
                    try:
                        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, 'موظف')", (new_user, new_pass))
                        conn.commit()
                        st.success(f"✅ تم تفعيل حساب الموظف المساعد {new_user} بنجاح.")
                    except sqlite3.IntegrityError:
                        st.error("عذراً، اسم المستخدم محجوز مسبقاً بنظام الشركة.")
            st.markdown("</div>", unsafe_allow_html=True)

    # --- واجهة الموظف المرتبة والحديثة ---
    elif st.session_state.role == "موظف":
        st.markdown(f"<h1>🙋‍♂️ مساحة عمل الموظف: {st.session_state.username}</h1>", unsafe_allow_html=True)
        emp_tab1, emp_tab2 = st.tabs(["📌 قائمة أعمالي الحالية", "📈 سجل أدائي ومعدل إنتاجيتي"])
        
        with emp_tab1:
            query = "SELECT id, title as 'موضوع العمل', inputs as 'البيانات والمعطيات الموفرة', status as 'حالة العمل الحالية', results as 'النتائج النهائية والتقييم' FROM tasks WHERE employee_id=?"
            my_tasks = pd.read_sql_query(query, conn, params=(st.session_state.user_id,))
            if not my_tasks.empty:
                for index, row in my_tasks.iterrows():
                    st.markdown(f"<div class='main-card'>", unsafe_allow_html=True)
                    st.markdown(f"<h3>📌 {row['موضوع العمل']}</h3>", unsafe_allow_html=True)
                    st.markdown(f"**حالة العمل الموثقة الآن:** `{row['حالة العمل الحالية']}`")
                    st.markdown("---")
                    st.markdown("**📥 المعطيات والبيانات المرسلة لك من الإدارة:**")
                    st.info(row['البيانات والمعطيات الموفرة'])
                    
                    st.markdown("**🏆 النتيجة المعتمدة وملاحظات التقييم:**")
                    if row['النتائج النهائية والتقييم']:
                        st.success(row['النتائج النهائية والتقييم'])
                    else:
                        st.warning("العمل بانتظار المراجعة والتدقيق لإدخال النتيجة النهائية.")
                    
                    st.markdown("---")
                    emp_status_update = st.selectbox("تحديث حالتك الحالية لإخطار المسؤول:", ["قيد الانتظار", "قيد التنفيذ"], key=f"status_{row['id']}")
                    if st.button("تحديث وإخطار الإدارة", key=f"btn_{row['id']}"):
                        cursor.execute("UPDATE tasks SET status=? WHERE id=?", (emp_status_update, row['id']))
                        conn.commit()
                        st.success("تم تحديث حالتك وإرسال إشعار للمسؤول.")
                        st.rerun()
                    st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("ممتاز! مساحة العمل نظيفة ولا توجد مهام معلقة مسندة إليك حالياً.")
                
        with emp_tab2:
            st.subheader("📈 مستوى الأداء الإنتاجي المرصود من الإدارة")
            my_prod_query = "SELECT period as 'الفترة الزمنية', rate as 'نسبة معدل الإنتاج (%)', notes as 'توصيات وتقييم الإدارة التفصيلي' FROM productivity WHERE employee_id=?"
            my_prod_df = pd.read_sql_query(my_prod_query, conn, params=(st.session_state.user_id,))
            if not my_prod_df.empty:
                latest_prod = my_prod_df.iloc[-1]
                st.metric(label=f"معدل الإنتاج الإجمالي المعتمد لك عن فترة ({latest_prod['الفترة الزمنية']})", value=f"{latest_prod['نسبة معدل الإنتاج (%)']}%")
                st.markdown("---")
                st.dataframe(my_prod_df, use_container_width=True)
            else:
                st.info("لم يتم تقييد أو رصد أي معدل إنتاجية دوري لحسابك حتى الآن.")
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import base64
from datetime import datetime

# పేజీ సెటప్
st.set_page_config(page_title="RVS Xerox & Online Services", page_icon="🖨️", layout="wide")

# ఫైల్ ప్రివ్యూ చూపించే ఫంక్షన్
def show_file_preview(file_bytes, file_name, file_type):
    if file_type in ["image/png", "image/jpeg", "image/jpg"]:
        st.image(file_bytes, caption=f"Preview: {file_name}", use_container_width=True)
    elif file_type == "application/pdf":
        base64_pdf = base64.b64encode(file_bytes).decode('utf-8')
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="420" type="application/pdf" style="border-radius: 8px; border: 1px solid #ddd;"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)
    else:
        st.warning("ఈ ఫైల్ ఫార్మాట్ ప్రివ్యూ సపోర్ట్ చేయదు.")

# డైరెక్ట్ ప్రింట్ విండో ఓపెన్ చేసే ఫంక్షన్ (Printer Popup కోసం)
def trigger_direct_print(file_bytes, file_type):
    b64_data = base64.b64encode(file_bytes).decode('utf-8')
    if file_type in ["image/png", "image/jpeg", "image/jpg"]:
        html_code = f"""
        <script>
            var printWin = window.open('', '_blank', 'width=800,height=600');
            printWin.document.write('<html><head><title>RVS Xerox Print</title></head><body style="margin:0; text-align:center;">');
            printWin.document.write('<img src="data:{file_type};base64,{b64_data}" style="max-width:100%; height:auto;" onload="window.print(); window.close();"/>');
            printWin.document.write('</body></html>');
            printWin.document.close();
        </script>
        """
        components.html(html_code, height=0)
    elif file_type == "application/pdf":
        html_code = f"""
        <script>
            var byteCharacters = atob("{b64_data}");
            var byteNumbers = new Array(byteCharacters.length);
            for (var i = 0; i < byteCharacters.length; i++) {{
                byteNumbers[i] = byteCharacters.charCodeAt(i);
            }}
            var byteArray = new Uint8Array(byteNumbers);
            var file = new Blob([byteArray], {{ type: 'application/pdf' }});
            var fileURL = URL.createObjectURL(file);
            var printWin = window.open(fileURL, '_blank');
            printWin.onload = function() {{
                printWin.print();
            }};
        </script>
        """
        components.html(html_code, height=0)

# Custom CSS - వెబ్‌పేజీ స్టైలింగ్ కోసం
st.markdown("""
<style>
    .stApp { background-color: #f4f7f6; }
    .main-banner {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 25px;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        margin-bottom: 25px;
    }
    .main-banner h1 { color: #ffffff; margin: 0; font-size: 2.2rem; font-weight: 700; }
    .main-banner p { color: #e0e8f5; margin: 5px 0 0 0; font-size: 1.05rem; }
    .card {
        background-color: white;
        padding: 22px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
        border-top: 4px solid #2a5298;
        margin-bottom: 20px;
    }
    .price-box {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        font-size: 1.4rem;
        font-weight: bold;
        margin: 15px 0;
        box-shadow: 0 4px 10px rgba(56, 239, 125, 0.3);
    }
    .stButton>button {
        background: linear-gradient(90deg, #ff512f 0%, #dd2476 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-size: 1rem;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 12px rgba(221, 36, 118, 0.4);
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        text-align: center;
        border-bottom: 4px solid #2a5298;
    }
    .metric-title { color: #666; font-size: 0.95rem; font-weight: 600; margin-bottom: 5px; }
    .metric-value { color: #1e3c72; font-size: 1.8rem; font-weight: 800; }
</style>
""", unsafe_allow_html=True)

# ఆర్డర్లు మరియు ప్రస్తుత పేజీ స్టేట్
if 'orders' not in st.session_state:
    st.session_state['orders'] = []
if 'page' not in st.session_state:
    st.session_state['page'] = "Customer Order (కస్టమర్ కోసం)"

# బానర్ డిస్‌ప్లే
st.markdown("""
<div class="main-banner">
    <h1>🖨️ RVS Xerox Prints & Online Services</h1>
    <p>Fast Printing • Lamination • Spiral Binding • Airtel SIM & MNP • MeeSeva Services</p>
</div>
""", unsafe_allow_html=True)

# సైడ్‌బార్ మెనూ
pages = ["Customer Order (కస్టమర్ కోసం)", "Shop Dashboard (ఓనర్ కోసం)"]
selected_page = st.sidebar.radio("📌 Navigation Menu:", pages, index=pages.index(st.session_state['page']))
st.session_state['page'] = selected_page

# ---------------------------------------------------------
# పేజీ 1: కస్టమర్ ఆర్డర్ పేజీ
# ---------------------------------------------------------
if st.session_state['page'] == "Customer Order (కస్టమర్ కోసం)":
    col1, col2 = st.columns([1.2, 1])
    
    with col1:
        st.markdown('<div class="card"><h3>📄 1. ఆర్డర్ వివరాలు (Order Details)</h3>', unsafe_allow_html=True)
        name = st.text_input("మీ పేరు (Customer Name)", placeholder="ఉదా: రవి కుమార్")
        phone = st.text_input("వాట్సాప్ నంబర్ (WhatsApp Number)", placeholder="ఉదా: 9876543210")
        service = st.selectbox("సర్వీస్ ఎంచుకోండి:", [
            "Black & White Print (₹5/page)", 
            "Color Print (₹10/page)", 
            "Lamination (₹30)", 
            "Spiral Binding (₹50)",
            "Airtel SIM / MNP / Online Service"
        ])
        pages_count = st.number_input("పేజీల సంఖ్య / క్వాంటిటీ:", min_value=1, value=1)
        uploaded_file = st.file_uploader("మీ డాక్యుమెంట్ అప్‌లోడ్ చేయండి (PDF/Image)", type=['pdf', 'png', 'jpg', 'jpeg'])
        
        if uploaded_file is not None:
            st.markdown("#### 👁️ డాక్యుమెంట్ ప్రివ్యూ (Document Preview):")
            show_file_preview(uploaded_file.getvalue(), uploaded_file.name, uploaded_file.type)
            
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card"><h3>💳 2. పేమెంట్ & కన్ఫర్మేషన్</h3>', unsafe_allow_html=True)
        
        price_map = {
            "Black & White Print (₹5/page)": 5,
            "Color Print (₹10/page)": 10,
            "Lamination (₹30)": 30,
            "Spiral Binding (₹50)": 50,
            "Airtel SIM / MNP / Online Service": 50
        }
        total_amount = price_map[service] * pages_count
        
        st.markdown(f'<div class="price-box">మొత్తం అమౌంట్: ₹{total_amount}</div>', unsafe_allow_html=True)
        
        payment_mode = st.radio("పేమెంట్ విధానం ఎంచుకోండి:", [
            "📱 UPI Online (PhonePe / GPay)", 
            "💵 Counter Cash (కౌంటర్ వద్ద క్యాష్)"
        ])
        
        if "UPI" in payment_mode:
            st.info("📲 **UPI ID:** `rvsxerox@upi` కి అమౌంట్ పంపించి కింది బటన్ నొక్కండి.")
        else:
            st.warning("💵 ప్రింట్ తీసుకునేటప్పుడు కౌంటర్ వద్ద క్యాష్ ఇవ్వండి.")
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("✅ Confirm Order", use_container_width=True):
            if name and phone:
                order_data = {
                    "Time": datetime.now().strftime("%I:%M %p"),
                    "Name": name,
                    "Phone": phone,
                    "Service": service,
                    "Qty": pages_count,
                    "Payment": "UPI" if "UPI" in payment_mode else "Counter Cash",
                    "Amount (₹)": total_amount,
                    "Status": "⏳ Pending Print",
                    "File Name": uploaded_file.name if uploaded_file else "No File",
                    "File Bytes": uploaded_file.getvalue() if uploaded_file else None,
                    "File Type": uploaded_file.type if uploaded_file else None
                }
                st.session_state['orders'].append(order_data)
                st.session_state['page'] = "Shop Dashboard (ఓనర్ కోసం)"
                st.rerun()
            else:
                st.error("⚠️ దయచేసి మీ పేరు మరియు ఫోన్ నంబర్ ఎంటర్ చేయండి.")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# పేజీ 2: షాప్ డ్యాష్‌బోర్డ్ (ఓనర్ కోసం - Check, Print & Complete)
# ---------------------------------------------------------
elif st.session_state['page'] == "Shop Dashboard (ఓనర్ కోసం)":
    top_col1, top_col2 = st.columns([3, 1])
    with top_col1:
        st.subheader("📊 షాప్ లైవ్ డ్యాష్‌బోర్డ్ (Today's Summary)")
    with top_col2:
        if st.button("➕ కొత్త ఆర్డర్ (New Order)", use_container_width=True):
            st.session_state['page'] = "Customer Order (కస్టమర్ కోసం)"
            st.rerun()
            
    if len(st.session_state['orders']) > 0:
        df = pd.DataFrame(st.session_state['orders'])
        
        total_sales = df["Amount (₹)"].sum()
        upi_sales = df[df["Payment"] == "UPI"]["Amount (₹)"].sum()
        cash_sales = df[df["Payment"] == "Counter Cash"]["Amount (₹)"].sum()
        total_orders = len(df)
        
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.markdown(f'<div class="metric-card"><div class="metric-title">మొత్తం ఆర్డర్లు</div><div class="metric-value">{total_orders}</div></div>', unsafe_allow_html=True)
        with m2:
            st.markdown(f'<div class="metric-card" style="border-color: #11998e;"><div class="metric-title">మొత్తం కలెక్షన్</div><div class="metric-value" style="color: #11998e;">₹{total_sales}</div></div>', unsafe_allow_html=True)
        with m3:
            st.markdown(f'<div class="metric-card" style="border-color: #ff512f;"><div class="metric-title">UPI ఆన్‌లైన్</div><div class="metric-value" style="color: #ff512f;">₹{upi_sales}</div></div>', unsafe_allow_html=True)
        with m4:
            st.markdown(f'<div class="metric-card" style="border-color: #f7971e;"><div class="metric-title">Counter Cash</div><div class="metric-value" style="color: #f7971e;">₹{cash_sales}</div></div>', unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ఆర్డర్ల లిస్ట్ టేబుల్
        display_df = df[["Time", "Name", "Phone", "Service", "Qty", "Payment", "Amount (₹)", "Status"]]
        st.markdown('<div class="card"><h4>📋 కస్టమర్ ఆర్డర్ల లిస్ట్ (Live Orders)</h4>', unsafe_allow_html=True)
        st.dataframe(display_df.iloc[::-1], use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # ఓనర్ కోసం ఫైల్ చెక్ & డైరెక్ట్ ప్రింట్ సెక్షన్
        st.markdown('<div class="card"><h4>🖨️ ఆర్డర్ చెక్ & డైరెక్ట్ ప్రింట్ (Check Document & Connect Printer)</h4>', unsafe_allow_html=True)
        
        # కొత్త ఆర్డర్ ముందు కనిపించేలా రివర్స్ ఇండెక్స్
        for rev_idx in range(len(st.session_state['orders']) - 1, -1, -1):
            order = st.session_state['orders'][rev_idx]
            order_num = rev_idx + 1
            
            with st.expander(f"Order #{order_num} | {order['Name']} ({order['Phone']}) | {order['Service']} | {order['Status']}", expanded=(order['Status'] == "⏳ Pending Print")):
                info_col, action_col = st.columns([1, 1.5])
                
                with info_col:
                    st.write(f"**⏰ సమయం:** {order['Time']}")
                    st.write(f"**💳 పేమెంట్:** {order['Payment']} (**₹{order['Amount (₹)']}**)")
                    st.write(f"**📄 పేజీలు / క్వాంటిటీ:** {order['Qty']}")
                    st.write(f"**📌 స్టేటస్:** {order['Status']}")
                    
                    st.markdown("---")
                    if order["File Bytes"] is not None:
                        # 1. డైరెక్ట్ ప్రింట్ బటన్ (ప్రింటర్ కనెక్ట్ చేయడానికి)
                        if st.button(f"🖨️ Connect Printer & Print Now", key=f"print_btn_{rev_idx}", use_container_width=True):
                            trigger_direct_print(order["File Bytes"], order["File Type"])
                            
                        # 2. డౌన్‌లోడ్ బటన్ (బ్యాకప్ కోసం)
                        st.download_button(
                            label=f"⬇️ Download File ({order['File Name']})",
                            data=order["File Bytes"],
                            file_name=order["File Name"],
                            mime=order["File Type"],
                            key=f"dl_{rev_idx}",
                            use_container_width=True
                        )
                    else:
                        st.info("ఫైల్ అప్‌లోడ్ చేయబడలేదు.")
                        
                    # 3. ప్రింట్ పూర్తయ్యాక స్టేటస్ మార్చుకునే బటన్
                    if order["Status"] == "⏳ Pending Print":
                        if st.button("✅ Mark as Printed (పూర్తయింది)", key=f"done_{rev_idx}", use_container_width=True):
                            st.session_state['orders'][rev_idx]['Status'] = "✅ Printed"
                            st.rerun()

                with action_col:
                    st.markdown("**👁️ డాక్యుమెంట్ ప్రివ్యూ (Check Before Print):**")
                    if order["File Bytes"] is not None:
                        show_file_preview(order["File Bytes"], order["File Name"], order["File Type"])
                    else:
                        st.warning("ప్రివ్యూ అందుబాటులో లేదు.")
                        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("📭 ఇంకా ఎలాంటి ఆర్డర్లు రాలేదు. కస్టమర్ పేజీ నుండి మొదటి ఆర్డర్ వేయండి.")

import streamlit as st
import time

# Page Config mimicking M365 Copilot Sidebar
st.set_page_config(page_title="Northstar Sales Agent", page_icon="🤖", layout="centered")

st.markdown("""
    <style>
    .stChatMessage {
        background-color: #f3f2f1;
        border-radius: 10px;
        padding: 10px;
        color: black !important; /* Forces black text */
    }
    .stMarkdown p {
        color: black !important;
    }
    .stChatInput {position: fixed; bottom: 30px;}
    </style>
""", unsafe_allow_html=True)

st.title("🤖 Northstar Sales Agent")
st.caption("Microsoft 365 Copilot Extension | Context: Sales Proposal Generation")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm the Northstar Sales Agent. I can help you draft proposals using data from Salesforce, Outlook, and our OneDrive templates. \n\nWhich client are we working on today?"}
    ]

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Type your request here..."):
    # User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Simulation Logic (The "Agent" Brain)
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # SCENARIO 1: Identifying the Client
        if "acme" in prompt.lower() or "client" in prompt.lower():
            steps = [
                "🔍 **Scanning M365 Graph:** Found recent emails with Acme Corp (Alice Smith)...",
                "📊 **Querying Salesforce:** Opportunity value $50k, Stage: Negotiation...",
                "📂 **Locating Assets:** Found 'Standard_SaaS_Proposal_v2.docx' in SharePoint...",
                "✅ **Context Gathered.** I see a thread discussing the 'Enterprise Plan' with a focus on security compliance."
            ]
            for step in steps:
                message_placeholder.markdown(step)
                time.sleep(1.5) # Simulate processing time
            
            full_response = """I've gathered the context for **Acme Corp**.
            
* **Contact:** Alice Smith (CTO)
* **Pain Point:** Security Compliance & API Integration
* **Deal Size:** $50,000
* **Template:** Enterprise SaaS Proposal

Shall I draft the initial proposal document using the *'Security First'* narrative?"""
        
        # SCENARIO 2: Drafting the Document
        elif "yes" in prompt.lower() or "draft" in prompt.lower():
            message_placeholder.markdown("📝 **Orchestrating Word Agent:** Inserting clauses...")
            time.sleep(2)
            
            full_response = """### 📄 Proposal Draft Generated (v1)

**Executive Summary:**
Northstar Enterprises is pleased to propose our Enterprise Plan to Acme Corp. recognizing your critical need for ISO 27001 compliance...

**Pricing:**
* Platform Fee: $45,000
* Implementation: $5,000
* **Total:** $50,000

**Next Steps:**
I have created a temporary Word file: `Acme_Proposal_Draft_v1.docx`. 

⚠️ **Alert:** The pricing is 5% below the standard floor. Do you want me to route this to @Sarah (Sales Manager) for approval on Teams?"""

        # SCENARIO 3: Manager Approval / Routing
        elif "approve" in prompt.lower() or "route" in prompt.lower() or "sarah" in prompt.lower():
            message_placeholder.markdown("🔄 **Calling Teams API:** Sending Adaptive Card to Sarah...")
            time.sleep(2)
            full_response = "✅ **Request Sent.** Sarah has been notified via Teams. I will notify you once the approval status changes. Is there anything else?"

        # Fallback
        else:
            full_response = "I am a prototype agent. Please ask me to 'Start a proposal for Acme Corp' to demonstrate the workflow."

        message_placeholder.markdown(full_response)
        st.session_state.messages.append({"role": "assistant", "content": full_response})
"""
Pre-structured Q&A seed data derived from the Gymelite system documentation (PDF pages 1-117).
Contains detailed entries for all sections of the application.
"""

SEED_KNOWLEDGE_BASE = [
    # ─── DASHBOARD ────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Dashboard in Gymelite?",
        "answer": (
            "The Gymelite Dashboard provides a quick overview of gym performance, "
            "member statistics, revenue, enrollments, and payment reminders. "
            "It acts as the primary hub for monitoring daily gym operations."
        ),
        "category": "dashboard",
        "tags": ["dashboard", "overview", "statistics"]
    },
    {
        "question": "Where is the Total Members card located and what is its function?",
        "answer": (
            "The 'Total Members' card is located in the top row, first card on the Dashboard. "
            "It displays the total number of registered members in your gym."
        ),
        "category": "dashboard",
        "tags": ["members", "dashboard", "statistics"]
    },
    {
        "question": "How does the Expiring Soon feature work on the Dashboard?",
        "answer": (
            "The 'Expiring Soon' card is located in the top row, second card on the Dashboard. "
            "It displays the number of members whose plans are expiring. Clicking the card opens a "
            "list of these members. From here, you can perform actions like 'Renew Plan' or 'Send Reminder'. "
            "You can also filter this list by 3 Days, 5 Days, or 7 Days."
        ),
        "category": "dashboard",
        "tags": ["expiry", "reminders", "dashboard", "filters"]
    },
    {
        "question": "What is the Expired Plans card on the Dashboard and what actions can be taken?",
        "answer": (
            "The 'Expired Plans' card is located in the top row, third card on the Dashboard. "
            "It displays the number of members whose plans have expired. Clicking the card opens "
            "the list of expired members where you can perform 'Renew Plan' or 'Send Reminder'."
        ),
        "category": "dashboard",
        "tags": ["expired", "renew", "reminders", "dashboard"]
    },
    {
        "question": "Where is Member Churn displayed and what does it measure?",
        "answer": (
            "Member Churn is displayed on the top row, fourth card of the Dashboard. "
            "It calculates and displays the member churn percentage of the gym to help you track retention."
        ),
        "category": "dashboard",
        "tags": ["churn", "retention", "dashboard"]
    },
    {
        "question": "What are the Business Growth and Collected (Monthly) cards on the Dashboard?",
        "answer": (
            "1. Business Growth: Located on the second row, first card. It displays the business growth performance.\n"
            "2. Collected (Monthly): Located on the second row, fourth card. It displays the total amount collected during the current month."
        ),
        "category": "dashboard",
        "tags": ["growth", "revenue", "collections", "dashboard"]
    },
    {
        "question": "How do I see Today's Birthdays and send wishes?",
        "answer": (
            "Today's Birthdays is displayed on the second row, second card of the Dashboard. "
            "It shows members having birthdays today. Clicking the card opens the birthday members list "
            "where you can click 'Send Birthday Wish'."
        ),
        "category": "dashboard",
        "tags": ["birthdays", "wishes", "dashboard"]
    },
    {
        "question": "What actions are available on the Pending Dues card on the Dashboard?",
        "answer": (
            "The 'Pending Dues' card is on the second row, third card. It displays the total pending dues amount. "
            "Clicking it opens the list of members with pending dues. Available actions include: "
            "1. Send Reminder\n2. Settle Due\n3. Renew Plan"
        ),
        "category": "dashboard",
        "tags": ["dues", "reminders", "settle", "dashboard"]
    },
    {
        "question": "What charts are available on the Dashboard for analytics?",
        "answer": (
            "The Dashboard has two key analytical charts in the middle section:\n"
            "- Revenue Analytics (Middle left): Displays the gym's revenue trend using a weekly graph to help monitor performance.\n"
            "- Joins Analytics (Middle right): Displays daily member enrollments using a graph to monitor new registrations."
        ),
        "category": "dashboard",
        "tags": ["charts", "analytics", "revenue", "registrations"]
    },
    {
        "question": "What is the Payment Panel on the Dashboard and what tabs does it contain?",
        "answer": (
            "The Payment Panel is located in the bottom section of the Dashboard. "
            "It displays members based on payment-related categories under four tabs: "
            "Unpaid, Expiring, Expired, and Birthdays. Its purpose is to quickly access members "
            "requiring payment follow-up, plan renewal, or birthday wishes."
        ),
        "category": "dashboard",
        "tags": ["payments", "unpaid", "expiry", "dashboard"]
    },

    # ─── MEMBERS ──────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Members page?",
        "answer": (
            "The Members page allows gym owners to manage all gym members. "
            "You can search and filter members, view membership details, manage dues, and perform member-related actions."
        ),
        "category": "members",
        "tags": ["members", "management", "overview"]
    },
    {
        "question": "How do I switch between list and card views on the Members page?",
        "answer": (
            "Use the View Toggle located in the top right corner of the Members page to switch "
            "between List View and Card View."
        ),
        "category": "members",
        "tags": ["view", "toggle", "layout"]
    },
    {
        "question": "How do I add or register a new member in Gymelite?",
        "answer": (
            "To register a new member:\n"
            "1. Go to the Members page.\n"
            "2. Click the 'Member Onboarding' button (often labeled as 'Add Member', 'New Member', or 'Register Member') "
            "located in the top right corner, next to the view toggle.\n"
            "3. Fill in the required details in the onboarding form."
        ),
        "category": "members",
        "tags": ["onboarding", "register", "new member"]
    },
    {
        "question": "What criteria can I use to search and filter members?",
        "answer": (
            "Search: You can search members using their name, phone number, or plan name in the search box below the header.\n"
            "Filters (Right side of search box): You can filter the member list based on status:\n"
            "- All Status\n- Active Only\n- Frozen Only\n- Pending Dues\n- Expiring Soon\n- Expired"
        ),
        "category": "members",
        "tags": ["search", "filter", "status"]
    },
    {
        "question": "What information is displayed in the columns of the Member List?",
        "answer": (
            "The Member List displays up to 10 members per page with the following columns:\n"
            "1. Athlete Column: Displays member's profile picture, full name, and registered mobile number.\n"
            "2. Plan Column: Displays current plan, membership status (e.g., Active, Expired), and expiry date.\n"
            "3. Due Amount Column: Displays the pending due amount.\n"
            "4. Actions: Action buttons for reminder, settlement, editing, and deletion."
        ),
        "category": "members",
        "tags": ["list", "columns", "athlete", "plan", "dues"]
    },
    {
        "question": "How do I send a reminder or settle dues for a specific member?",
        "answer": (
            "In the Member List, under the Actions column:\n"
            "- Send Reminder (First action button): Used to send reminder messages to the selected member (Keywords: Reminder, Message Member).\n"
            "- Due Settlement (Second action button): Used to record or settle the selected member's pending payment (Keywords: Collect Payment, Receive Payment, Settlement)."
        ),
        "category": "members",
        "tags": ["reminder", "settlement", "payment", "actions"]
    },
    {
        "question": "How do I edit or delete a member?",
        "answer": (
            "In the Member List, under the Actions column:\n"
            "- Edit Member (Third action button): Allows editing the member's profile and membership details (Keywords: Edit Profile, Update Member).\n"
            "- Delete Member (Fourth action button): Permanently removes the selected member from the gym records."
        ),
        "category": "members",
        "tags": ["edit", "delete", "actions"]
    },

    # ─── ATTENDANCE ───────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Attendance page in Gymelite?",
        "answer": (
            "The Attendance page is designed to manage daily member attendance, "
            "monitor attendance analytics, and perform member check-ins."
        ),
        "category": "attendance",
        "tags": ["attendance", "overview", "check-in"]
    },
    {
        "question": "How do I select or change the attendance date?",
        "answer": (
            "Use the Attendance Date selector located in the top right corner. "
            "You can navigate using the 'Previous Day' and 'Next Day' buttons."
        ),
        "category": "attendance",
        "tags": ["date", "navigation"]
    },
    {
        "question": "What are the Present Counter and Peak Counter on the Attendance page?",
        "answer": (
            "- Present Counter: Located beside the date selector. It displays the total number of members marked present for the selected date.\n"
            "- Peak Counter: Located beside the Present Counter. It displays the peak occupancy percentage for the selected date."
        ),
        "category": "attendance",
        "tags": ["present", "peak", "occupancy", "counters"]
    },
    {
        "question": "What is the Consistency Matrix in attendance?",
        "answer": (
            "Located in the top left section, the Consistency Matrix displays member attendance consistency "
            "as a heatmap for the last 365 days. Darker and lighter colors represent different attendance densities."
        ),
        "category": "attendance",
        "tags": ["matrix", "heatmap", "consistency"]
    },
    {
        "question": "What is the Live Session Load and what batches does it show?",
        "answer": (
            "Located in the top right section, it displays attendance statistics for each workout batch. "
            "Available information includes:\n"
            "- Morning Batch\n- Evening Batch\n- Present Percentage\n- Coming Members\n- Total Onboarded Members"
        ),
        "category": "attendance",
        "tags": ["live load", "batches", "statistics"]
    },
    {
        "question": "What views are available under Attendance Trends?",
        "answer": (
            "Located in the middle section, Attendance Trends displays attendance patterns using graphical analytics. "
            "You can switch between Weekly, Monthly, and Yearly views."
        ),
        "category": "attendance",
        "tags": ["trends", "charts", "views"]
    },
    {
        "question": "How do I search and filter members on the Attendance page?",
        "answer": (
            "Search: Use the search box above the attendance table to search members by name or registered mobile number.\n"
            "Filter: Use the Attendance Filter on the right side of the search box to filter by status:\n"
            "- All\n- Present\n- Absent\n- Late\n- Unmarked"
        ),
        "category": "attendance",
        "tags": ["search", "filter", "status"]
    },
    {
        "question": "How do I mark attendance or check in a member manually?",
        "answer": (
            "In the Attendance List (bottom section) which displays Athlete, Batch, Status, and Actions:\n"
            "Find the member and under the Actions column, click 'Check In' (Keywords: Mark Attendance, Check Member) "
            "to mark them present, absent, or late."
        ),
        "category": "attendance",
        "tags": ["check-in", "manual", "mark attendance"]
    },

    # ─── CLASS SCHEDULING ─────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Class Scheduling page?",
        "answer": (
            "Class Scheduling allows you to create class templates, schedule fitness sessions, "
            "manage session rosters, and monitor class performance."
        ),
        "category": "class_scheduling",
        "tags": ["scheduling", "classes", "templates"]
    },
    {
        "question": "What are the navigation tabs under Class Scheduling?",
        "answer": (
            "Located below the page header, the available tabs are:\n"
            "1. Schedules Calendar\n"
            "2. Class Templates\n"
            "3. Session Roster\n"
            "4. Performance & Analytics"
        ),
        "category": "class_scheduling",
        "tags": ["navigation", "tabs"]
    },
    {
        "question": "How do I create a new class template?",
        "answer": (
            "1. Go to the Class Templates tab.\n"
            "2. Click 'Add Template' in the top right corner (opens the Create Class Template popup).\n"
            "3. Fill in the fields: Class Name / Title, Description, Category, Duration (Minutes), Default Slots Cap, Premium Class, and Credits Required Per Booking.\n"
            "4. Click 'Create Template'."
        ),
        "category": "class_scheduling",
        "tags": ["templates", "create class", "credits"]
    },
    {
        "question": "How do I schedule a session from a template?",
        "answer": (
            "1. Click 'Schedule Session' in the top right corner (opens the Schedule Session popup).\n"
            "2. Fill in the fields: Select Class Template, Assigned Trainer, Date & Start Time, Maximum Capacity, and Trainer's Session Cut.\n"
            "3. Click 'Schedule Session'."
        ),
        "category": "class_scheduling",
        "tags": ["schedule session", "trainer", "capacity"]
    },
    {
        "question": "How does the Schedules Calendar work?",
        "answer": (
            "Located on the first tab, the calendar displays scheduled sessions using a Weekly or Monthly view. "
            "Selecting a specific date displays all scheduled sessions for that day on the right side."
        ),
        "category": "class_scheduling",
        "tags": ["calendar", "weekly", "monthly"]
    },
    {
        "question": "What information is shown in Scheduled Sessions and what actions can be taken?",
        "answer": (
            "For the selected date, the Scheduled Sessions list shows:\n"
            "- Class Name, Category, Description, Session Time, Session Duration, Roster Count, Assigned Trainer, Credits Per Slot, and Session Status.\n"
            "Available Actions:\n"
            "- View Roster (opens the Session Roster page for the selected session)\n"
            "- Complete Session\n- Cancel Session"
        ),
        "category": "class_scheduling",
        "tags": ["session list", "actions", "cancel", "complete"]
    },
    {
        "question": "How do I access and use the Session Roster and Door Check-in Scanner?",
        "answer": (
            "Access: Go to Schedules Calendar, select the date, click 'View Roster' on the desired session card. "
            "This opens the Session Roster page showing Reserved Members and Reservation Count.\n"
            "Door Check-in Scanner: Located on the right side of the Session Roster page. Click 'Start Scanning' "
            "to scan a member's QR code via camera to check them into the session automatically."
        ),
        "category": "class_scheduling",
        "tags": ["roster", "qr scan", "camera scan", "check-in"]
    },
    {
        "question": "What metrics are available under Class Performance & Analytics?",
        "answer": (
            "In the fourth tab, select the month in 'Performance Month' to view:\n"
            "- Performance Summary: Classes Held, Total Bookings, Average Show-up Rate, Credits Spent.\n"
            "- Class Performance Metrics (table): Class Name, Category, Sessions Held, Slots Booked, Average Booking Rate, Average Show-up Rate, Credits Spent. "
            "Helps track which classes are performing best."
        ),
        "category": "class_scheduling",
        "tags": ["analytics", "metrics", "performance"]
    },

    # ─── GYM STORE CONSOLE ────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Gym Store Console?",
        "answer": (
            "The Gym Store Console allows you to manage inventory products, "
            "process pickup orders, complete sales, handle offline POS billing, and monitor store performance."
        ),
        "category": "store",
        "tags": ["store", "pos", "inventory", "overview"]
    },
    {
        "question": "What are the main tabs in the Gym Store Console?",
        "answer": (
            "The available tabs are:\n"
            "1. Pickup (pending order requests)\n"
            "2. Fulfilled (completed orders)\n"
            "3. Inventory Manager (product catalog)\n"
            "4. Offline POS (reception billing)"
        ),
        "category": "store",
        "tags": ["navigation", "tabs"]
    },
    {
        "question": "What metrics are displayed in the Store Summary?",
        "answer": (
            "The Store Summary displays overall store statistics:\n"
            "- Supplement Revenue\n- Active Pickups\n- Completed Sales\n- Inventory Items"
        ),
        "category": "store",
        "tags": ["metrics", "summary", "revenue"]
    },
    {
        "question": "How do pickup orders work in the Gym Store?",
        "answer": (
            "Workflow:\n"
            "1. Member places a pickup request from the Member Portal.\n"
            "2. The request appears in the Pickup tab (Pickup Queue showing Member Name, Mobile, Ordered Items, Order Amount, Order Time).\n"
            "3. Click 'Select Order' to load details into the Quick POS Desk.\n"
            "4. Choose payment method (UPI, Cash, Card) and collect payment.\n"
            "5. Click 'Confirm Paid & Handover' to complete the order.\n"
            "6. The order automatically moves to the Fulfilled tab."
        ),
        "category": "store",
        "tags": ["pickup", "orders", "quick pos", "workflow"]
    },
    {
        "question": "How do I manage products in the Inventory Manager?",
        "answer": (
            "Under the Inventory Manager tab, you can search products by title, filter by category, "
            "and switch between Grid View (displays cards) and Tracker View (displays table of stock, sales, revenue, trend, status).\n"
            "To add a product, click 'Add Product' and fill in: Product Name, Base Price / MRP, Discount Percentage, "
            "Initial Stock, Category, Product Images (max 2), Description, and Catalog Display Status (Active/Hidden)."
        ),
        "category": "store",
        "tags": ["inventory", "add product", "catalog", "views"]
    },
    {
        "question": "What is the difference between Active and Hidden display status in the Gym Store?",
        "answer": (
            "- Active Display: The product becomes immediately visible to gym members in the Member Portal after creation.\n"
            "- Hidden: The product is created but remains hidden from gym members until it is made active later."
        ),
        "category": "store",
        "tags": ["catalog", "display status", "active", "hidden"]
    },
    {
        "question": "How do I perform an Offline POS Reception Sale?",
        "answer": (
            "Use the Offline POS tab to sell products directly from the reception without a pre-created pickup request:\n"
            "1. Search products by name and select the product.\n"
            "2. Adjust quantity.\n"
            "3. Search and select the gym member (by name or phone number).\n"
            "4. Add an optional extra discount.\n"
            "5. Select the payment method (UPI, Cash, Card).\n"
            "6. Click 'Place POS Purchase'."
        ),
        "category": "store",
        "tags": ["pos", "reception sale", "offline pos", "billing"]
    },

    # ─── TRANSACTIONS ─────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Transactions page?",
        "answer": (
            "The Transactions page is used to track all income and expense transactions, "
            "manually record financial entries, and maintain a complete cash flow history."
        ),
        "category": "transactions",
        "tags": ["transactions", "finance", "cash flow"]
    },
    {
        "question": "How do I record a manual income or expense transaction?",
        "answer": (
            "1. Go to Transactions.\n"
            "2. Click 'New Entry' (opens the Financial Entry form).\n"
            "3. Choose Record Type: Expense or Income.\n"
            "4. Fill in: Title, Category, Transaction Date, Amount, and Description.\n"
            "5. Click 'Add Record'."
        ),
        "category": "transactions",
        "tags": ["new entry", "manual entry", "income", "expense"]
    },
    {
        "question": "Where do transaction categories come from?",
        "answer": (
            "Category options depend on the record type:\n"
            "- Expense categories are loaded from Settings → Data Labels → Expense Categories (e.g., Rent, Utilities, Salaries, Equipment, Maintenance, Marketing, Inventory, SaaS Subscription).\n"
            "- Income categories are loaded from Settings → Data Labels → Income Categories (e.g., Membership, Personal Training, Supplements, Merchandise, Events)."
        ),
        "category": "transactions",
        "tags": ["categories", "settings", "labels"]
    },
    {
        "question": "How do I filter the Transactions list?",
        "answer": (
            "You can filter transactions by:\n"
            "- Transaction Type: Switch between Expenses and Income tabs.\n"
            "- Category Filter: Filter by specific customizable categories.\n"
            "- Date Range Filter: Filter between a start and end date.\n"
            "Click 'Clear' to remove all filters."
        ),
        "category": "transactions",
        "tags": ["filter", "categories", "date range"]
    },
    {
        "question": "What are Automatic Transactions in Gymelite?",
        "answer": (
            "Gymelite automatically records system-generated financial transactions. "
            "Manual entry is not required for these. They include:\n"
            "- Member Renewal Payments\n- Membership Freeze Charges\n- Product Sales\n- SaaS Subscription Charges\n"
            "These are automatically assigned the correct transaction type (Income/Expense) and category."
        ),
        "category": "transactions",
        "tags": ["automatic", "system transactions", "renewals"]
    },

    # ─── LEAD CRM ─────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Lead CRM page?",
        "answer": (
            "Lead CRM helps capture, organize, track, and convert gym inquiries into active members."
        ),
        "category": "crm",
        "tags": ["crm", "leads", "inquiries", "conversion"]
    },
    {
        "question": "What view modes are available in Lead CRM?",
        "answer": (
            "You can switch between:\n"
            "- Board View: A Kanban board layout for managing stages of inquiries.\n"
            "- List View: A table format of all inquiries."
        ),
        "category": "crm",
        "tags": ["views", "kanban", "board", "list"]
    },
    {
        "question": "How do I capture or add a new CRM lead?",
        "answer": (
            "1. Click 'Capture Lead' (opens the New CRM Lead form).\n"
            "2. Enter the fields: Athlete Name, Contact Phone, and Lead Source.\n"
            "3. Click 'Record Lead'."
        ),
        "category": "crm",
        "tags": ["new lead", "capture lead", "inquiry"]
    },
    {
        "question": "What metrics are shown in the Lead Summary?",
        "answer": (
            "The Lead Summary displays overall inquiry statistics:\n"
            "- Total Leads\n- Converted Leads\n- Conversion Rate\n- Pending Follow-ups"
        ),
        "category": "crm",
        "tags": ["summary", "metrics", "statistics"]
    },
    {
        "question": "How can I search, filter, and sort leads?",
        "answer": (
            "Search: Search using the lead's name or registered mobile number.\n"
            "Filter: Filter by Lead Source (e.g., Walk-in, WhatsApp, Website, Instagram, Facebook, Referral).\n"
            "Sort: Sort by Newest First, Oldest First, Name (A-Z), or Name (Z-A)."
        ),
        "category": "crm",
        "tags": ["search", "filter", "sorting", "sources"]
    },

    # ─── MEMBERSHIP PLANS ─────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Membership Plans page?",
        "answer": (
            "The Membership Plans page allows you to create and manage gym membership plans and class pass plans."
        ),
        "category": "plans",
        "tags": ["plans", "membership", "creation"]
    },
    {
        "question": "How do I create a new membership plan or package?",
        "answer": (
            "1. Click 'Create Plan' (opens the New Package form).\n"
            "2. Fill in: Plan Name, Class Credits, Duration (Months), Price, and Features (bullet points).\n"
            "3. Click 'Save Plan'."
        ),
        "category": "plans",
        "tags": ["create plan", "new package", "pricing"]
    },
    {
        "question": "How do Class Credits work in membership plans?",
        "answer": (
            "Class Credits define the number of class bookings included with the membership:\n"
            "- Members receive the specified number of class credits.\n"
            "- Enter 0 if the membership should not include class bookings.\n"
            "- Credits are deducted whenever a member books a class based on the class template's credit requirement."
        ),
        "category": "plans",
        "tags": ["credits", "class booking", "rules"]
    },
    {
        "question": "What happens if I edit a membership plan?",
        "answer": (
            "When you edit a membership plan, changes are applied to both future enrollments "
            "and members who are already enrolled in the plan. Existing members automatically receive "
            "the updated plan details."
        ),
        "category": "plans",
        "tags": ["edit plan", "rules", "updates"]
    },
    {
        "question": "What is the rule for deleting a membership plan?",
        "answer": (
            "A plan with enrolled members cannot be deleted directly:\n"
            "1. If members are enrolled, Gymelite will ask you to select another fallback membership plan.\n"
            "2. All active members are moved to the selected fallback plan.\n"
            "3. After all members are transferred, the original plan is deleted."
        ),
        "category": "plans",
        "tags": ["delete plan", "fallback plan", "transfer members"]
    },

    # ─── COMMUNICATION HUB ────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Communication Hub?",
        "answer": (
            "The Communication Hub allows you to create, manage, and test WhatsApp message templates "
            "used by Gymelite for automated member communication."
        ),
        "category": "communication",
        "tags": ["communication", "whatsapp", "templates"]
    },
    {
        "question": "Is SMS support available in the Communication Hub?",
        "answer": (
            "SMS support is currently listed under filters, but it is currently unavailable. "
            "Only WhatsApp is supported for automated communication."
        ),
        "category": "communication",
        "tags": ["sms", "channel filter", "status"]
    },
    {
        "question": "How do I create a custom WhatsApp message template?",
        "answer": (
            "1. Click 'New Template'.\n"
            "2. Fill in: Channel (WhatsApp), Category, Title, and Message Content.\n"
            "3. You can insert Smart Tokens (like {{name}}, {{dueAmount}}, {{gymName}}) to customize messages.\n"
            "4. Click 'Save Template'."
        ),
        "category": "communication",
        "tags": ["create template", "whatsapp template", "tokens"]
    },
    {
        "question": "What are Smart Tokens and how do they work in templates?",
        "answer": (
            "Smart Tokens insert dynamic values into templates. During message delivery, Gymelite automatically "
            "replaces each token with the corresponding member information. Examples:\n"
            "- {{name}} → Member Name (e.g. Ajay Singh)\n"
            "- {{dueAmount}} → Pending Due (e.g. ₹2,500)\n"
            "- {{gymName}} → Gym Name (e.g. Elite Fitness)\n"
            "- {{dueDate}} → Due Date"
        ),
        "category": "communication",
        "tags": ["tokens", "smart tokens", "dynamic values"]
    },
    {
        "question": "What is the difference between User-created and System templates?",
        "answer": (
            "- User-created templates: Can be edited or deleted completely.\n"
            "- System templates: Built-in templates required for automated flows (e.g., Welcome Message, Invoice Generated, Payment Receipt, Inactivity Nudge, Membership Expiring, Birthday Wish). "
            "System templates cannot be deleted, and their Title or Category cannot be changed, but their message content CAN be edited."
        ),
        "category": "communication",
        "tags": ["system templates", "permissions", "rules"]
    },
    {
        "question": "How do I test a WhatsApp message template?",
        "answer": (
            "Workflow:\n"
            "1. In the Template List, click 'Test' on the desired template.\n"
            "2. Gymelite checks if WhatsApp Automation is connected.\n"
            "3. If connected, the test message is sent to the target phone using the connected WhatsApp number.\n"
            "4. If not connected, it redirects you to the settings page to connect WhatsApp first."
        ),
        "category": "communication",
        "tags": ["test template", "whatsapp integration", "workflow"]
    },
    {
        "question": "How do I connect WhatsApp to Gymelite?",
        "answer": (
            "Go to Settings → Alerts & WhatsApp → WhatsApp Automation:\n"
            "1. Click 'Link WhatsApp' (a QR Code will be displayed).\n"
            "2. Open WhatsApp on your mobile phone.\n"
            "3. Tap the three-dot menu (Android) or Settings (iPhone) and select 'Linked Devices'.\n"
            "4. Tap 'Link a Device' and scan the QR Code displayed on Gymelite.\n"
            "5. Wait until the connection is successfully established."
        ),
        "category": "communication",
        "tags": ["link whatsapp", "qr code", "linked devices"]
    },

    # ─── REPORTS ──────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Reports page in Gymelite?",
        "answer": (
            "The Reports page allows you to generate and download predefined or custom reports for gym records."
        ),
        "category": "reports",
        "tags": ["reports", "export", "download"]
    },
    {
        "question": "What Quick Reports are available for instant download and in what format?",
        "answer": (
            "Predefined Quick Reports available are:\n"
            "- Member Directory (complete list of members, contact, and plan details)\n"
            "- Unpaid Dues (list of members with pending dues)\n"
            "- Transactions (all income and expense logs)\n"
            "- Plan Performance (membership plan statistics)\n"
            "Format: Reports are downloaded in Excel (.xlsx) format and always contain the latest available data."
        ),
        "category": "reports",
        "tags": ["quick reports", "excel", "xlsx", "download"]
    },
    {
        "question": "How do I generate a Custom Export report?",
        "answer": (
            "To generate a custom report for a specific date range:\n"
            "1. Select fields: Report Type (Member Directory, Unpaid Dues, Transactions, Plan Performance).\n"
            "2. Set From Date and To Date.\n"
            "3. Click 'Generate'.\n"
            "4. Once the report status changes to 'Reports Ready', download the Excel sheet directly."
        ),
        "category": "reports",
        "tags": ["custom export", "date range", "generate report"]
    },

    # ─── PLAN INTELLIGENCE ────────────────────────────────────────────────────
    {
        "question": "What is Plan Intelligence in Gymelite?",
        "answer": (
            "Plan Intelligence is a dashboard page used to analyze membership plan performance, revenue, "
            "renewals, retention, attendance, and business trends to help gym owners understand which plans perform best."
        ),
        "category": "intelligence",
        "tags": ["plan intelligence", "analytics", "dashboard"]
    },
    {
        "question": "What filters are available in Plan Intelligence?",
        "answer": (
            "Filters affect all charts, KPIs, and tables on the page:\n"
            "- Time Preset: Today, Yesterday, This Week, Last Week, This Month, Last Month, This Year, Last Year, Custom Range.\n"
            "- Start Date & End Date.\n"
            "- Plan Filter: Choose 'All Plans' or filter by individual membership plans."
        ),
        "category": "intelligence",
        "tags": ["filters", "presets", "plan filter"]
    },
    {
        "question": "What Dashboard KPIs and metrics does Plan Intelligence show?",
        "answer": (
            "- Total Revenue: Total revenue generated from plan sales during the selected period (with a comparison to the previous matching period).\n"
            "- Total Sales: Number of memberships sold during the selected period (with comparison to previous period).\n"
            "- Active Members: Number of currently active members, plus a display of expired memberships.\n"
            "- Member Retention: Displays Renewal Rate and Cancellation Rate to show how successfully members renew vs how many leave."
        ),
        "category": "intelligence",
        "tags": ["kpis", "revenue", "sales", "retention"]
    },
    {
        "question": "What features help evaluate plan sales and performance?",
        "answer": (
            "- Revenue Trend: Visualizes revenue growth over time to identify seasonal trends or sudden shifts.\n"
            "- Plan Sales Count: Shows a bar chart/list of Plan Name vs Number of Sales.\n"
            "- Best Performing Plans: Cards highlighting the 'Most Profitable Plan' (highest revenue), 'Most Popular Plan' (highest sales), "
            "'Best Member Loyalty' (highest renewal rate/strongest retention), and 'Fastest Growing' (highest sales growth compared to previous period)."
        ),
        "category": "intelligence",
        "tags": ["sales", "loyalty", "growth", "trends"]
    },
    {
        "question": "What are Smart Insights under Plan Intelligence?",
        "answer": (
            "Smart Insights are automatically generated business insights based on current data. Types of insights include:\n"
            "- Revenue Insights, Growth Insights, Churn Warnings, Renewal Suggestions, Performance Highlights.\n"
            "Examples: Highlight the highest revenue-generating plan, warning on declining revenue, flagging plans with unusually high cancellations, "
            "or recommending marketing attention."
        ),
        "category": "intelligence",
        "tags": ["smart insights", "ai insights", "warnings"]
    },
    {
        "question": "What is the Attendance vs Retention analysis?",
        "answer": (
            "This section shows the relationship between average member attendance and renewal rates. "
            "It helps gym owners understand whether members who attend more frequently are also more likely to renew. "
            "Useful for measuring engagement and refining retention strategies."
        ),
        "category": "intelligence",
        "tags": ["attendance", "retention", "engagement"]
    },
    {
        "question": "What details are in the Plan Performance Table?",
        "answer": (
            "A comparison table displaying statistics for every plan. Columns show:\n"
            "Plan Name, Duration, Price, Total Sold, Revenue, Active, Expired, Renewal Rate, "
            "Average Attendance, Dues, and Growth (compared to the previous period)."
        ),
        "category": "intelligence",
        "tags": ["table", "performance table", "plan stats"]
    },

    # ─── GYM INTEL ────────────────────────────────────────────────────────────
    {
        "question": "What is Gym Intel in Gymelite?",
        "answer": (
            "Gym Intel is Gymelite's AI-powered business intelligence dashboard. It continuously analyzes "
            "your gym's data, predicts future revenue, identifies members at risk of leaving, and provides "
            "actionable recommendations to improve retention, renewals, attendance, and revenue. "
            "Unlike traditional reports, it focuses on future performance rather than historical data alone."
        ),
        "category": "intelligence",
        "tags": ["gym intel", "ai dashboard", "predictions", "business intelligence"]
    },
    {
        "question": "What is the Gym Health Vital Score and how is it calculated?",
        "answer": (
            "The Gym Health Vital Score is a score between 0-100 representing overall operational health.\n"
            "Status Levels:\n"
            "- 80-100: Excellent\n- 50-79: Stable / Good / Needs Attention\n- Below 50: Critical (Immediate attention required)\n"
            "Calculation formula: Calculated using a weighted combination of key performance indicators:\n"
            "- Member Retention Rate (40% weight)\n- New Member Growth (30% weight)\n- Cash Flow / Dues Ratio (30% weight)"
        ),
        "category": "intelligence",
        "tags": ["vital score", "health score", "calculation"]
    },
    {
        "question": "What is the Coach Recommendations Console in Gym Intel?",
        "answer": (
            "The Coach Recommendations Console provides AI-generated recommendations that highlight problems "
            "and suggest practical solutions. Types include: Plan Performance, Retention Crisis, Revenue Warning, "
            "Attendance Decline, Member Growth, Pending Dues, Staff Utilization, and Class Performance.\n"
            "Each recommendation includes:\n"
            "1. Problem (what issue was detected)\n"
            "2. Impact (how it affects business performance)\n"
            "3. Suggested Fix (practical solutions like offering renewal discounts, contacting inactive members, or launching promotional offers)."
        ),
        "category": "intelligence",
        "tags": ["recommendations", "business coach", "solutions"]
    },
    {
        "question": "How does Gym Intel predict future revenue?",
        "answer": (
            "Under 'Revenue Timeline & Projection', Gym Intel visualizes actual revenue (solid blue line) "
            "and revenue projection (dashed purple line). Future projections are generated using linear regression "
            "based on the last six months of historical revenue. It predicts the 'Next Month Forecast' split by:\n"
            "- Forecast Revenue: Estimated total revenue expected next month.\n"
            "- Committed Renewals: Revenue expected from active memberships scheduled for renewal.\n"
            "- Uncommitted Forecast: Predicted revenue from walk-ins, new enrollments, and late renewals.\n"
            "- Coach Note: Advice explaining how the forecast can be improved."
        ),
        "category": "intelligence",
        "tags": ["revenue forecast", "projections", "regression"]
    },
    {
        "question": "What is the Churn Prevention Hub in Gym Intel?",
        "answer": (
            "The Churn Prevention Hub automatically identifies members who are most likely to cancel their memberships. "
            "It classifies members into Risk Levels:\n"
            "- High Risk: Attendance dropped by >70% in the last 14 days, membership expires within 7 days, or member attended fewer than 3 sessions recently.\n"
            "- Medium Risk: No attendance in the last 7 days, pending dues, or reduced attendance trend.\n"
            "Displayed Info: Member Name, Risk Level, Trigger Reason, Dues/Plan, Last Attended date, Last Reminder sent.\n"
            "Mute Alerts: You can mute alerts for specific members to remove them from recommendations without affecting their membership status."
        ),
        "category": "intelligence",
        "tags": ["churn prevention", "risk analysis", "mute alerts"]
    },
    {
        "question": "What is the Comparison Studio in Gym Intel?",
        "answer": (
            "The Comparison Studio allows you to compare business performance between any two months (Period A vs Period B). "
            "It displays: Total Revenue, New Enrollments, Active Members, and Visits per Athlete, "
            "showing the values for both periods and the percentage increase or decrease."
        ),
        "category": "intelligence",
        "tags": ["comparison", "monthly compare", "studio"]
    },

    # ─── WORKOUT PLANNER ──────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Workout Planner?",
        "answer": (
            "The Workout Planner allows gym owners to create reusable workout templates, "
            "organize exercises day-wise, and assign workouts to members."
        ),
        "category": "workout",
        "tags": ["workout", "planner", "exercises"]
    },
    {
        "question": "How do I create and build a workout template?",
        "answer": (
            "1. Under 'Create Workout Template', enter details: Routine Title, Notes / Guidance, Difficulty, and Focus Goal.\n"
            "2. In the 'Workout Canvas', build workouts day-wise (Add Day, Rename Day, Duplicate Day, Delete Day).\n"
            "3. Search and Add Exercises to each day. Specify: Sets, Reps, Rest Time, Target Muscle, and Exercise Notes.\n"
            "4. Click 'Save Template' to store it in the library."
        ),
        "category": "workout",
        "tags": ["create workout", "canvas", "exercises", "sets"]
    },
    {
        "question": "How do I assign a workout template to a member?",
        "answer": (
            "1. In the Workout Template Library, open the desired template.\n"
            "2. Under 'Assign Workout', search for the member by name or phone.\n"
            "3. Select the member and click 'Assign & Share Workout'.\n"
            "Note: The original template remains unchanged; assigned workouts become member-specific and can be edited without affecting the library."
        ),
        "category": "workout",
        "tags": ["assign workout", "share workout", "member workout"]
    },

    # ─── PUSH ALERTS ──────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Push Alerts page?",
        "answer": (
            "Push Alerts allows gym owners to instantly send broadcast push notifications "
            "to members, staff, or both through the Gymelite mobile app."
        ),
        "category": "alerts",
        "tags": ["push alerts", "notifications", "broadcast"]
    },
    {
        "question": "How do I compose and dispatch a Push Alert?",
        "answer": (
            "1. Under 'Signal Composer', select Recipient Scope: All (Members & Staff), Members Only, or Staff Only.\n"
            "2. Filter Batch: Select 'All Batches' or choose a 'Specific Batch'.\n"
            "3. Enter Title (Headline) and Message (Main content).\n"
            "4. Click 'Dispatch Push Alert'.\n"
            "Note: The 'Target Summary' displays the total recipients selected before you send. The gateway must show 'Connected'."
        ),
        "category": "alerts",
        "tags": ["send notification", "composer", "recipients"]
    },
    {
        "question": "Where can I see the history of sent push notifications?",
        "answer": (
            "The 'Transmission Feed' displays the history of dispatched push notifications, "
            "including previously sent broadcasts, dispatch status, and logs."
        ),
        "category": "alerts",
        "tags": ["history", "transmission feed", "logs"]
    },

    # ─── PAYROLL ──────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Payroll module in Gymelite?",
        "answer": (
            "Payroll helps manage staff attendance, salary calculation, payslips, "
            "incentives, deductions, and payroll settings."
        ),
        "category": "payroll",
        "tags": ["payroll", "staff salary", "attendance"]
    },
    {
        "question": "How is staff attendance managed for payroll?",
        "answer": (
            "Under the Attendance section of Payroll:\n"
            "- You can select a staff member and mark them Present or Absent for specific days.\n"
            "- Rule: Every staff is automatically marked Present unless manually marked Absent.\n"
            "- Past attendance cannot be edited to maintain integrity. Backdated attendance changes are not allowed.\n"
            "- Fixed Holidays and Special Holidays are not counted as absences."
        ),
        "category": "payroll",
        "tags": ["staff attendance", "holidays", "absences"]
    },
    {
        "question": "How do I generate and manage staff payslips?",
        "answer": (
            "Under the Payslips section:\n"
            "- Click 'Generate Current Month Payslip' to calculate net payable based on attendance, basic salary, ledger additions/deductions, and incentives.\n"
            "- You can View Payslip, Print Payslip, or click 'Mark as Paid' to update payment status.\n"
            "- Previous payslips remain available for viewing and printing."
        ),
        "category": "payroll",
        "tags": ["payslips", "generate salary", "print payslip"]
    },
    {
        "question": "What is the Salary Ledger and how do I add manual adjustments?",
        "answer": (
            "The Ledger is used to manage manual salary adjustments:\n"
            "- To Add (Incentive/Bonus): Select 'Addition', enter the amount and reason, then click 'Add Entry'.\n"
            "- To Deduct (Advance/Fine): Select 'Deduction', enter the amount and reason, then click 'Add Entry'.\n"
            "- Rule: Deduction entries can be deleted manually. However, trainer class incentive entries generated automatically from scheduled classes are locked and cannot be deleted."
        ),
        "category": "payroll",
        "tags": ["salary ledger", "adjustments", "incentives", "deductions"]
    },
    {
        "question": "How do I configure payroll holidays and absent deductions?",
        "answer": (
            "In Payroll Settings:\n"
            "- Fixed Holidays: Select weekly holidays (e.g. Sundays). Changes apply to future dates. Salary is not deducted for these.\n"
            "- Special Holidays: Mark specific dates as holidays with a reason (no salary deduction).\n"
            "- Absent Deduction: Set a custom deduction amount per absence. If left blank or set to 0, it defaults to prorated deduction (Basic Salary ÷ 30)."
        ),
        "category": "payroll",
        "tags": ["payroll settings", "holidays", "absent deduction"]
    },

    # ─── STAFF ────────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Staff page in Gymelite?",
        "answer": (
            "The Staff page allows gym owners to manage employees, including enrollment, profile updates, "
            "password resets, and staff removal."
        ),
        "category": "staff",
        "tags": ["staff", "employees", "management"]
    },
    {
        "question": "How do I enroll or add a new staff member?",
        "answer": (
            "1. Under 'Enroll Staff', fill in the fields: Profile Photo (optional), Full Name, Role (Trainer, Receptionist, Manager, Cleaner), "
            "Phone Number (required), Email (optional), Monthly Salary, Absent Deduction (optional), and Joining Date.\n"
            "2. Click 'Add Staff' or 'Staff Enrollment'."
        ),
        "category": "staff",
        "tags": ["enroll staff", "add employee", "salary"]
    },
    {
        "question": "What actions can I perform on individual staff accounts?",
        "answer": (
            "Under 'Staff Actions', select a staff member to:\n"
            "- Reset Password\n- Edit Staff Details\n- Delete Staff (Requires confirmation; deletion is logged in the Audit Log)."
        ),
        "category": "staff",
        "tags": ["staff actions", "reset password", "delete staff"]
    },

    # ─── ARCHIVE ──────────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Archive page?",
        "answer": (
            "The Archive page stores deactivated members and staff, allowing recovery or permanent deletion."
        ),
        "category": "archive",
        "tags": ["archive", "deactivated", "recovery"]
    },
    {
        "question": "How do I restore or permanently delete a record from the Archive?",
        "answer": (
            "Under 'Archived Records' (divided into Athletes and Staff Members):\n"
            "- Search for the record by name.\n"
            "- Actions:\n"
            "  1. Restore Record: Restores the member or staff with all associated data, making them active again.\n"
            "  2. Purge Forever: Permanently and irreversibly deletes the archived record from the database (requires confirmation).\n"
            "- You can also use 'Purge All' to permanently delete every archived record at once."
        ),
        "category": "archive",
        "tags": ["restore", "purge", "permanent delete"]
    },

    # ─── ACCESS TERMINAL ──────────────────────────────────────────────────────
    {
        "question": "What is the Access Terminal and what is its purpose?",
        "answer": (
            "The Access Terminal allows gym owners to manage module access and permissions for each staff member."
        ),
        "category": "access",
        "tags": ["access terminal", "permissions", "roles"]
    },
    {
        "question": "What modules can be authorized or restricted for staff?",
        "answer": (
            "You can enable/disable access to modules grouped by:\n"
            "- Management: Dashboard, Members, Workout Planner, Classes, Freeze Access, Plans, Inquiries.\n"
            "- Finance: Expenses, Staff, Payroll.\n"
            "- Communication: Templates, Push Alerts.\n"
            "- Analytics: Reports, Plan Intel, Gym Intel.\n"
            "- Security: Activity Log, Archive.\n"
            "- System: Settings.\n"
            "Note: Permission changes take effect immediately, and restricted modules are hidden from that staff member."
        ),
        "category": "access",
        "tags": ["modules", "restrictions", "permissions"]
    },
    {
        "question": "What are the default permissions based on staff roles?",
        "answer": (
            "Every newly enrolled staff member receives default permissions:\n"
            "- Managers: Highest level of access (full access).\n"
            "- Trainers: Can access workout-related modules (Workout Planner, Classes) but restricted from staff, payroll, security, finance, or analytics by default.\n"
            "- Receptionists: Can manage members, classes, inquiries, and templates, but have limited administrative/settings access.\n"
            "- Cleaners/Other: Receive minimal permissions.\n"
            "Note: Gym owners can customize these permissions for any staff member at any time."
        ),
        "category": "access",
        "tags": ["default permissions", "manager", "trainer", "receptionist"]
    },

    # ─── ACTIVITY LOG ─────────────────────────────────────────────────────────
    {
        "question": "What is the purpose of the Activity Log?",
        "answer": (
            "The Activity Log records important actions performed in Gymelite for security, auditing, and recovery. "
            "It provides a complete audit trail for accountability."
        ),
        "category": "logs",
        "tags": ["activity log", "audit log", "security"]
    },
    {
        "question": "What details does each Activity Record show?",
        "answer": (
            "Each record in the chronological log shows:\n"
            "- Activity Type (e.g. Staff Added, Member Added, Payroll Updated, Payslip Generated, Workout Assigned, Plan Created, Settings Updated)\n"
            "- Date & Time\n- Action Details\n- Operator (User who performed the action)\n- Status"
        ),
        "category": "logs",
        "tags": ["activity details", "operator", "audit trail"]
    },
    {
        "question": "How do Reversible Actions work in the Activity Log?",
        "answer": (
            "The Activity Log allows eligible actions to be undone:\n"
            "- Rule: Only supported actions can be reversed.\n"
            "- Time Limit: Undo is available for up to 24 hours after the action. After 24 hours, the action becomes permanent."
        ),
        "category": "logs",
        "tags": ["undo", "reversible actions", "recovery"]
    },

    # ─── HELP & SUPPORT ───────────────────────────────────────────────────────
    {
        "question": "What support channels are available in Gymelite?",
        "answer": (
            "Under Help & Support, the available support options are:\n"
            "- WhatsApp Support (Chat Now)\n- Call Support (Call Now)\n- Email Support (Send Email)\n"
            "- Video Tutorials (Watch Tutorials)\n- Feedback & Suggestions (Submit Feedback)\n"
            "- Request a Feature\n"
            "Note: Use WhatsApp/Call for urgent issues, and Email for billing/account queries."
        ),
        "category": "support",
        "tags": ["support channels", "contact", "tutorials"]
    },
    {
        "question": "Where can I find the FAQ section and what topics are covered?",
        "answer": (
            "The FAQ section is available on the Help & Support page. It provides expandable answers to common questions on:\n"
            "- Adding Members, Staff Access, Invoice Customization, Expense Tracking, Plan Expiry."
        ),
        "category": "support",
        "tags": ["faq", "help articles", "common questions"]
    },

    # ─── SETTINGS & INTEGRATIONS ──────────────────────────────────────────────
    {
        "question": "What general settings can I configure in Gymelite?",
        "answer": (
            "Under Settings, you can manage:\n"
            "- My Profile: Name, Email, Phone Number, Security Status.\n"
            "- Gym Details: Gym Name, Business Website, Address, GST Number, Country, Currency, Timezone.\n"
            "- Gym Branches: Add, edit, or delete branches (members belong to specific branches).\n"
            "- Danger Zone: Permanently and irreversibly delete the entire gym workspace (all members, staff, settings are removed)."
        ),
        "category": "settings",
        "tags": ["profile", "gym details", "branches", "danger zone"]
    },
    {
        "question": "How do I set up QR Code Access Control for member attendance?",
        "answer": (
            "To allow members to check in by scanning a Gym QR code:\n"
            "1. Go to Settings → Attendance.\n"
            "2. Under QR Code Access Control, enable 'Member Scans Gym QR'.\n"
            "3. (Optional) Enable 'Geofencing (200m)' to restrict check-ins to the gym vicinity.\n"
            "4. While standing at your gym, click 'Pin Location' to save the coordinate.\n"
            "5. Click 'Print QR Code' and place it at the gym entrance."
        ),
        "category": "settings",
        "tags": ["qr attendance", "geofencing", "check-in setup"]
    },
    {
        "question": "What biometric devices are supported and how do I connect them?",
        "answer": (
            "Gymelite supports direct cloud and desktop-based biometric integration:\n"
            "- Direct Cloud (ADMS Protocol): Supported for ZKTeco, eSSL, or other devices using ZKTeco hardware. "
            "To connect, find the device's Serial Number (SN), enter it in the ADMS settings field, configure the Gate Relay Time, and save.\n"
            "- Universal Desktop Bridge (Gymelite SDK): Used for devices without ADMS support (e.g., Hikvision, Dahua, Suprema). "
            "To connect, download and install the Gymelite Desktop Bridge on a Windows PC, connect the device to the computer, "
            "sign in using your Gymelite account, and it will automatically sync attendance and device events."
        ),
        "category": "settings",
        "tags": ["biometric", "zkteco", "essl", "desktop bridge", "sdk"]
    },
    {
        "question": "How do I create and manage Gym Batches in settings?",
        "answer": (
            "Go to Settings → Gym Batches:\n"
            "1. Click 'Add Batch'.\n"
            "2. Enter Batch Name, Capacity limit (maximum members), Start Time, and End Time.\n"
            "3. Click 'Save Batch'.\n"
            "Note: Batches (e.g., Morning, Evening, Ladies Batch) help control capacity and prevent overcrowding."
        ),
        "category": "settings",
        "tags": ["gym batches", "capacity control", "time slots"]
    },
    {
        "question": "How do I manage Data Labels in settings?",
        "answer": (
            "Go to Settings → Data Labels. Here you can customize categories used across the system:\n"
            "- Expense Categories (Rent, Utilities, Salaries, Equipment, Maintenance, Marketing, Inventory, SaaS)\n"
            "- Income Categories (Membership, Personal Training, Supplements, Merchandise, Events, Miscellaneous)\n"
            "- Acquisition Sources (Walk-in, WhatsApp, Website, Instagram, Facebook, Referral)\n"
            "- Inventory Product Categories (Supplements, Drinks, Merchandise, Gear)\n"
            "- Class Session Categories (Yoga, Zumba, CrossFit, HIIT, Pilates, Cardio, Strength)\n"
            "Adding a label makes it available immediately. Removing a label does not alter existing records that use it."
        ),
        "category": "settings",
        "tags": ["data labels", "custom categories", "acquisition"]
    },
    {
        "question": "How do I customize Invoice and Receipt settings?",
        "answer": (
            "Go to Settings → Invoices:\n"
            "- Displayed Information: Toggle showing Display Picture/Logo, GST Number, Contact Information, and Address on invoices.\n"
            "- Footer Information: Add Custom Notes (e.g., 'Thank you for training with us') and Terms & Conditions (e.g., 'Fees are non-refundable')."
        ),
        "category": "settings",
        "tags": ["invoice settings", "receipts", "terms", "gst"]
    },
    {
        "question": "How do I configure automated Push Notifications and WhatsApp settings?",
        "answer": (
            "Go to Settings → Alerts & WhatsApp:\n"
            "- Push Notifications: Turn on 'Enable Device Push Notifications' and toggle specific automations: "
            "Welcome Messages, Today's Expiring, 3 Days Expiring, Birthday Wishes, Inactivity Reminders, and Class Session Reminders. "
            "Requires members to have the Gymelite app installed.\n"
            "- WhatsApp Automation: Link your WhatsApp account (requires scanning a QR code), set a Daily Delivery Cap "
            "to prevent number flagging, and enable automations (Welcome, Expiring Reminders, Birthday Wishes, Payment Receipts, "
            "Send Invoices Automatically, Inactivity, Class Reminders, and Pending Balance Follow-ups)."
        ),
        "category": "settings",
        "tags": ["alerts", "notifications", "whatsapp automation", "daily cap"]
    }
]

from bot.app.utils.whatsapp_api import send_message, send_interactive_buttons, send_interactive_list
from bot.services.user_service import get_user_by_phone
from bot.services.account_service import get_account_balance
from bot.services.session_service import update_session_state, get_session
from bot.services.transaction_service import get_last_transactions

message = "Would you like to avail another service? Choose an option below:"
btn_titles = ["Account Options", "Transactions", "Profile"]

def format_transactions(transactions):
    msg = "📊 Last 5 Transactions\n\n"
    for i, t in enumerate(transactions, 1):
        date = t.transaction_date.strftime("%d %b %Y")
        sign = "+" if t.transaction_type == "credit" else "-"
        icon = "🟢" if t.transaction_type == "credit" else "🔴"
        msg += (
            f"{i}️⃣ {t.description}\n"
            f"💰 {icon} {sign}{t.amount} PKR\n"
            f"📅 {date}\n"
            f"━━━━━━━━━━━━━━\n"
        )
    return msg

async def handle_message(db, phone: str, text: str):
    text_clean = text.strip().lower()
    user = get_user_by_phone(db, phone)

    if not user:
        send_message(phone, "User not found in system")
        return

    session_obj = get_session(db, phone)
    
    current_state = session_obj.current_state if session_obj else "MAIN_MENU"

    if text_clean in ["hi", "hello", "go_to_main_menu"]:
        update_session_state(db, phone, "MAIN_MENU")
        send_interactive_buttons(
            phone=phone,
            body_text="Welcome to Banking Bot. Choose an option below:",
            button_titles=btn_titles
        )
        return

    if current_state == "MAIN_MENU":
        
        if text_clean == "account options":
            update_session_state(db, phone, "ACCOUNT_SUBMENU")
            
            account_rows = [
                {"id": "sub_view_balance", "title": "Balance Inquiry", "description": "Check current available balance"},
                {"id": "sub_view_status", "title": "Account Status", "description": "View account level and flags"},
                {"id": "go_to_main_menu", "title": "Go To Main Menu", "description": "Return to primary selections"}
            ]
            send_interactive_list(
                phone=phone,
                body_text="💳 Account Services Menu\n\nSelect a sub-feature from the list popup below:",
                button_text="📂 Select Feature",
                menu_title="Account Management",
                rows=account_rows
            )
            return

        elif text_clean == "transactions":
            update_session_state(db, phone, "TRANSACTIONS_SUBMENU")
            
            tx_rows = [
                {"id": "sub_mini_statement", "title": "Mini Statement", "description": "View last 5 transactions here"},
                {"id": "sub_email_statement", "title": "Email Statement", "description": "Send PDF statement to email"},
                {"id": "go_to_main_menu", "title": "Go To Main Menu", "description": "Return to primary selections"}
            ]
            send_interactive_list(
                phone=phone,
                body_text="📊 Transactions & Statements Menu\n\nSelect an option below:",
                button_text="📂 Select Action",
                menu_title="Statement Options",
                rows=tx_rows
            )
            return

        elif text_clean == "profile":
            update_session_state(db, phone, "PROFILE_SUBMENU")
            
            profile_rows = [
                {"id": "sub_view_profile", "title": "View Profile Details", "description": "Show name and linked number"},
                {"id": "go_to_main_menu", "title": "Go To Main Menu", "description": "Return to primary selections"}
            ]
            send_interactive_list(
                phone=phone,
                body_text="👤 Personal Profile Menu\n\nSelect an options layout:",
                button_text="📂 Select Detail",
                menu_title="User Profile",
                rows=profile_rows
            )
            return

    if current_state == "ACCOUNT_SUBMENU":
        if text_clean == "sub_view_balance":
            balance = get_account_balance(db, user.id)
            send_message(phone, f"💰 Your Account Balance is: PKR {balance}")
            
            update_session_state(db, phone, "MAIN_MENU")
            send_interactive_buttons(phone, message, btn_titles)
            return
            
        elif text_clean == "sub_view_status":
            send_message(phone, "🟢 Your Account status is Active (Tier-1 Level).")
            
            update_session_state(db, phone, "MAIN_MENU")
            send_interactive_buttons(phone, message, btn_titles)
            return


    if current_state == "TRANSACTIONS_SUBMENU":
        if text_clean == "sub_mini_statement":
            transactions = get_last_transactions(db, user.id)
            send_message(phone, format_transactions(transactions))
            
            update_session_state(db, phone, "MAIN_MENU")
            send_interactive_buttons(phone, message, btn_titles)
            return
            
        elif text_clean == "sub_email_statement":
            send_message(phone, "📧 Full transaction statement has been emailed to you.")
            
            update_session_state(db, phone, "MAIN_MENU")
            send_interactive_buttons(phone, message, btn_titles)
            return

    if current_state == "PROFILE_SUBMENU":
        if text_clean == "sub_view_profile":
            profile_info = f"👤 Name: {user.full_name}\n📱 Phone: {user.phone_number}"
            send_message(phone, profile_info)
            
            update_session_state(db, phone, "MAIN_MENU")
            send_interactive_buttons(phone, message, btn_titles)
            return

    # Fallback response context if input fails validation
    send_interactive_buttons(
        phone=phone,
        body_text="❌ Invalid selection. Please use the menu system below:",
        button_titles=btn_titles
    )
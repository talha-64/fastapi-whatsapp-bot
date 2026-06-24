from bot.app.utils.whatsapp_api import send_message, send_interactive_buttons
from bot.services.user_service import get_user_by_phone
from bot.services.account_service import get_account_balance
from bot.services.session_service import update_session_state
from bot.services.transaction_service import get_last_transactions

def format_transactions(transactions):
    message = "📊 Last 5 Transactions\n\n"
    for i, t in enumerate(transactions, 1):
        date = t.transaction_date.strftime("%d %b %Y")
        sign = "+" if t.transaction_type == "credit" else "-"
        icon = "🟢" if t.transaction_type == "credit" else "🔴"
        message += (
            f"{i}️⃣ {t.description}\n"
            f"💰 {icon} {sign}{t.amount} PKR\n"
            f"📅 {date}\n"
            f"━━━━━━━━━━━━━━\n"
        )
    return message

async def handle_message(db, phone: str, text: str):
    text_clean = text.strip().lower()
    user = get_user_by_phone(db, phone)

    if not user:
        send_message(phone, "User not found in system")
        return

    
    if text_clean in ["hi", "hello", "back"]:
        update_session_state(db, phone, "MAIN_MENU")
        send_interactive_buttons(
            phone=phone,
            body_text="👋 Welcome to Banking Bot. Choose an option below:",
            button_titles=["Account Balance", "Transactions", "Profile"]
        )
        return

    if text_clean == "account balance":
        update_session_state(db, phone, "ACCOUNT_MENU")
        balance = get_account_balance(db, user.id)
        
        send_interactive_buttons(
            phone=phone,
            body_text=f"💰 Your Account Balance is: PKR {balance}",
            button_titles=["Back"]
        )
        return

    if text_clean == "transactions":
        update_session_state(db, phone, "TRANSACTIONS_MENU")
        transactions = get_last_transactions(db, user.id)
        formatted_msg = format_transactions(transactions)
        
        send_interactive_buttons(
            phone=phone,
            body_text=formatted_msg,
            button_titles=["Back"]
        )
        return

    if text_clean == "profile":
        update_session_state(db, phone, "PROFILE_MENU")
        profile_info = f"👤 Name: {user.full_name}\n📱 Phone: {user.phone_number}"
        
        send_interactive_buttons(
            phone=phone,
            body_text=profile_info,
            button_titles=["Back"]
        )
        return

    send_interactive_buttons(
        phone=phone,
        body_text="❌ Invalid option. Please use the selection buttons below:",
        button_titles=["Account Balance", "Transactions", "Profile"]
    )
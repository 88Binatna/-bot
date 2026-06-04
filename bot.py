import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, CallbackQueryHandler, MessageHandler, filters

# تفعيل تسجيل الأخطاء
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

TOKEN = "8793094851:AAHjUbqfNnHlQ60j14HB8Ksl7mlMoEQe75w"

# 1. الترحيب الأساسي مع زر المبيعات الجديد
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = "✨ **مرحباً بك في عالم بيانانا (Baynana)!**\nأنا مدير العمليات الذكي. كيف يمكنني خدمتك اليوم؟"
    keyboard = [
        [InlineKeyboardButton("📋 خدماتنا", callback_data='services')],
        [InlineKeyboardButton("📞 تواصل مباشر", callback_data='contact')],
        [InlineKeyboardButton("🚀 طلب خدمة", callback_data='order')],
        [InlineKeyboardButton("💎 امتلك بوت خاص بك", callback_data='buy_bot')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode='Markdown')

# 2. معالجة الأزرار (بما فيها زر المبيعات)
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'services':
        await query.edit_message_text(text="📦 **خدماتنا:**\n- تطوير البرمجيات.\n- تصميم الهوية البصرية.\n- إدارة المشاريع الرقمية.")
    elif query.data == 'contact':
        await query.edit_message_text(text="📞 **قنوات التواصل:**\nواتساب: https://wa.me/212771788862\nتليجرام: https://t.me/289714")
    elif query.data == 'order':
        await query.edit_message_text(text="📝 **يرجى كتابة تفاصيل طلبك:** سيتواصل معك أحد أعضاء الفريق قريباً!")
    elif query.data == 'buy_bot':
        await query.edit_message_text(
            text=(
                "💎 **هل تريد بوت خاص بك وبمشروعك؟**\n\n"
                "أنا 'مدير بيانانا الرقمي'، وأستطيع أن أكون وجهك الذكي أمام عملائك 24/7.\n"
                "سأقوم ببرمجة بوت مشابه لي تماماً ليقوم بالرد، التنظيم، وإدارة المبيعات.\n\n"
                "🚀 **للحصول على نسختك الخاصة، تواصل معي مباشرة:**\n"
                "https://wa.me/212771788862"
            ),
            parse_mode='Markdown'
        )

# 3. ذكاء الفهم (الرد على أي كلام)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if any(word in text for word in ["مرحبا", "أهل", "السلام"]):
        await update.message.reply_text("أهلاً بك في بيانانا. أنا العقل المدبر، كيف يمكنني مساعدتك اليوم؟")
    elif any(word in text for word in ["طلب", "خدمة", "أريد"]):
        await update.message.reply_text("طلباتك أولوية في بيانانا. تواصل معنا عبر زر 'تواصل مباشر' أو اكتب لي تفاصيل طلبك هنا.")
    else:
        await update.message.reply_text("جاري تحليل طلبك... بيانانا في خدمتك. هل تود رؤية خدماتنا أم التواصل المباشر؟")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("بوت بيانانا يعمل الآن كمدير مبيعات ذكي...")
    app.run_polling()
  

"""Layer 17: Telegram Bot — @DrishtiIntelBot"""
import asyncio, json
from loguru import logger
from backend.config import settings

async def start_bot():
    if not settings.telegram_bot_token:
        logger.warning("Telegram bot token not configured"); return
    try:
        from telegram.ext import Application, CommandHandler, MessageHandler, filters
        from telegram import Update
        from telegram.ext import ContextTypes
        
        app = Application.builder().token(settings.telegram_bot_token).build()
        
        async def cmd_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                "🇮🇳 *DRISHTI v5.3 SARVATRA*\n\nCommands:\n"
                "/brief — Top 3 threats\n/query [topic] — Intelligence query\n"
                "/market — Market data\n/hormuz — Strait status\n/schemes — Scheme alerts",
                parse_mode="Markdown")
        
        async def cmd_brief(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
            from backend.database import get_redis
            redis = get_redis()
            if redis:
                raw = await redis.lrange("drishti:alerts:recent", 0, 2)
                if raw:
                    msg = "📊 *DRISHTI BRIEF*\n\n"
                    for r in raw:
                        a = json.loads(r)
                        msg += f"{'🔴' if a.get('level')=='CRITICAL' else '🟠'} *{a.get('level','HIGH')}*: {a.get('title','')}\n"
                    await update.message.reply_text(msg, parse_mode="Markdown"); return
            await update.message.reply_text("No active alerts")
        
        async def cmd_market(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
            from backend.layer08_market.market_data import fetch_market_data
            data = await fetch_market_data()
            brent = data.get("brent",{}).get("value","N/A")
            inr = data.get("inr_usd",{}).get("value","N/A")
            nifty = data.get("nifty50",{}).get("value","N/A")
            await update.message.reply_text(
                f"📈 *MARKET UPDATE*\nBrent Crude: ${brent}\nINR/USD: {inr}\nNIFTY50: {nifty}",
                parse_mode="Markdown")
        
        async def cmd_query(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
            q = " ".join(ctx.args) if ctx.args else "Latest India threats"
            from backend.layer16_rag.query_engine import query_intelligence
            result = await query_intelligence(q)
            ans = result["answer"][:800]
            await update.message.reply_text(f"🧠 *DRISHTI ANALYSIS*\n\n{ans}", parse_mode="Markdown")
        
        app.add_handler(CommandHandler("start", cmd_start))
        app.add_handler(CommandHandler("brief", cmd_brief))
        app.add_handler(CommandHandler("market", cmd_market))
        app.add_handler(CommandHandler("query", cmd_query))
        
        logger.info("✅ Telegram bot started")
        await app.run_polling()
    except Exception as e:
        logger.error(f"Telegram bot error: {e}")

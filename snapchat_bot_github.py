# -*- coding: utf-8 -*-
"""
SNAPCHAT BOT - GITHUB VERSION (OPTIMIZED & FIXED)
Maximum speed + Status notifications + Screenshot batching
"""

import asyncio
from playwright.async_api import async_playwright
import os
import sys
import aiohttp
import json
from datetime import datetime
import hashlib

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# =============================================
# CONFIGURATION
# =============================================
TOKEN = "8591363467:AAEkogtkz6Susp9qc7C84rR4TETKi0DJAyQ"
CHAT_ID = "8069383011"

# Session Data - Extracted from your logged-in Snapchat session
SESSION_STORAGE = {'cookies': [{'name': 'sc-dweb-allocation', 'value': '58', 'domain': '.snapchat.com', 'path': '/', 'expires': 1775060832.668789, 'httpOnly': False, 'secure': True, 'sameSite': 'Lax'}, {'name': '_gid', 'value': 'GA1.2.97668018.1769852938', 'domain': '.snapchat.com', 'path': '/', 'expires': 1769963177, 'httpOnly': False, 'secure': False, 'sameSite': 'Lax'}, {'name': 'sc-language', 'value': 'en-US', 'domain': '.snapchat.com', 'path': '/', 'expires': 1801388937, 'httpOnly': False, 'secure': True, 'sameSite': 'Lax'}, {'name': 'EssentialSession', 'value': 'true', 'domain': '.snapchat.com', 'path': '/', 'expires': 1801388937, 'httpOnly': False, 'secure': True, 'sameSite': 'Lax'}, {'name': 'sc-wcid', 'value': '73f95f00-65d9-4f17-8bc6-1a13e9135f4a', 'domain': '.snapchat.com', 'path': '/', 'expires': 1801412782, 'httpOnly': False, 'secure': True, 'sameSite': 'Lax'}, {'name': 'blizzard_client_id', 'value': 'aa75ab85-efaf-40ae-bd19-598d17882879:1769852937996', 'domain': '.snapchat.com', 'path': '/', 'expires': 1772444937, 'httpOnly': False, 'secure': False, 'sameSite': 'Lax'}, {'name': '__Host-X-Snap-Client-Cookie', 'value': 'CAISOiB6G/tfhuAbI5k9+w+/7XanZsulJUORZbFTXwWe8ybQeeRU9vLtx7OJG7sbLFkJhGSEc8haSxXawcI', 'domain': 'accounts.snapchat.com', 'path': '/', 'expires': 1801412799.547224, 'httpOnly': True, 'secure': True, 'sameSite': 'None'}, {'name': 'sc-a-csrf', 'value': 'true', 'domain': 'accounts.snapchat.com', 'path': '/', 'expires': 1801412799.547334, 'httpOnly': False, 'secure': True, 'sameSite': 'None'}, {'name': 'NID', 'value': '528=RWcjNnSAQm7CZo79lqAc2gw8v-naZizCh-GrTl46NdsEF0_Bg-YG-yAA_eJYhOXccW-FAIb7ExL-1yDz7sAkzaz4jQ3OYo_1RqMfj-fRHloSoE0QqalgAqBCUd2SvgqdTvahcgRkHkWgsaaDaM_LsFjYpAO6uSWYAuWKRGXBNoq5UhvuQ1xBTRYVV6fAIIqlB6x_0NQOAE3RadGf', 'domain': '.google.com', 'path': '/', 'expires': 1785664143.689939, 'httpOnly': True, 'secure': True, 'sameSite': 'None'}, {'name': '_sc-sid', 'value': '75432ded-6121-4fcf-b8fb-5711f02b9bb7', 'domain': '.snapchat.com', 'path': '/', 'expires': 1769878586, 'httpOnly': False, 'secure': True, 'sameSite': 'Lax'}, {'name': 'blizzard_web_session_id', 'value': 'HbyBhDXyBQKRZhHB', 'domain': '.snapchat.com', 'path': '/', 'expires': 1769878632, 'httpOnly': False, 'secure': False, 'sameSite': 'Lax'}, {'name': '_ga', 'value': 'GA1.1.2068116262.1769852938', 'domain': '.snapchat.com', 'path': '/', 'expires': 1804436777.249651, 'httpOnly': False, 'secure': False, 'sameSite': 'Lax'}, {'name': '_ga_DPDHJB4310', 'value': 'GS2.1.s1769876736$o2$g1$t1769876782$j12$l0$h0', 'domain': '.snapchat.com', 'path': '/', 'expires': 1804436782.235324, 'httpOnly': False, 'secure': False, 'sameSite': 'Lax'}, {'name': 'sc-a-nonce', 'value': 'f55fc358-c64d-4106-bc8c-868e9a414144', 'domain': '.snapchat.com', 'path': '/', 'expires': 1801412799.547493, 'httpOnly': True, 'secure': True, 'sameSite': 'None'}, {'name': '__Host-sc-a-nonce', 'value': 'f55fc358-c64d-4106-bc8c-868e9a414144', 'domain': 'accounts.snapchat.com', 'path': '/', 'expires': 1801412799.547865, 'httpOnly': True, 'secure': True, 'sameSite': 'None'}, {'name': '__Host-sc-a-auth-session', 'value': 'hCgwKCjE3NjU3NjA0MTgSqAHWej6vQM4X5-35A_dF4ZMARKT36WaH-ooZQy974NzSft5YF_XSE12fd5-6m8lGL4GZT8r05sChvUT7EwC2C2AmG8mMESnU0neW6rcl6Wbxxg31XzWkt4JQmxto0YE73fbvgMHenS6q-6CRbBAacMdabyKW2G_za0Q3iLcdxkkPL2LqD7nbbrny2hjoiIxiedab3Y2fucjj59o38txnzwv6vC9Yi3RMpHw', 'domain': 'accounts.snapchat.com', 'path': '/', 'expires': 1801412798.494347, 'httpOnly': True, 'secure': True, 'sameSite': 'None'}], 'origins': [{'origin': 'https://www.snapchat.com', 'localStorage': [{'name': 'lensPerformanceResult', 'value': '{"cluster":5,"benchmarks":[{"name":"gflops","value":1456.8355165789828}],"webglRendererInfo":"ANGLE (NVIDIA, NVIDIA GeForce GTX 660 (0x000011C0) Direct3D11 vs_5_0 ps_5_0, D3D11)"}'}, {'name': 'pwa_prompt_dismiss_count', 'value': '5'}, {'name': 'first_time_load', 'value': '{"bundle":false,"serviceWorker":false}'}, {'name': 'uds.e2eeIdentityKey.shared', 'value': '[{"data":"CgBxfT7OKihqjy3ppT1AeHqy3ynnW3g6V9HyhGONV21jHGrqw286ThGEnCVcMTu5S8Q7wV5rL3phmCTqePqtjZTDm5AdKsvHjXqqoSE0z48hYYHhhcuaUmCfqprd1RHzd27Bzo+x/HG8PaU4ffqjf2TbTNJ/XZ8hjB7qphuskfiACc+b9/L+LGEoGKqEyOhpMo97qFH8vthCKjdkP9WlMX3ogDBHzUMlhnU4LCKRtzw=","lastUpdatedTimestamp":1769876834661}]'}, {'name': 'preauthRedirectUserPercentile', 'value': '79.6'}, {'name': 'lastPreauthRedirect', 'value': '1769876776153'}, {'name': 'uds.spotlight_view_history.223988383058310', 'value': '"[]"'}, {'name': 'uds.spotlight_open_state.223988383058310', 'value': '"false"'}, {'name': 'active_tab.id', 'value': '8f490204-0481-4beb-a784-b0fbbf478049'}, {'name': 'browser_notification_permission', 'value': 'default'}, {'name': 'loglevel', 'value': 'INFO'}, {'name': 'sc-waid', 'value': 'owEBAkykIgbZOftHGOXhDhoDWO62UNlqpEZ11zCiPSIYjDOXloAkgcgO5ZjRgpQWdxYcB7Qx2KKiPkLCYL0AEPnmsywmit3yM3rUftj9XuOwxhAiBovhu5SsCF/VMjgZdyATM6fh7Tlx0OKiZiLxgfm2nfU0PdVg+vk8+7oS2yUYPe2XQz04JoNTHQLugpBuwvsRLBJL76fIBUP2yBpI8J7pR4BzuJD8Y64i2luMWg69nizGkqX7Qj1UTbT6ja67oA4SjqPAvbm1moBacLAgqZC65/uPQ1B+3WW5w6XkOWzLURcxNrOupFJS9Enue8Ek2QIzGHlJIN8MMLBoB1SxonIv'}, {'name': 'sc-cld-1', 'value': 'eyJub3RpZmljYXRpb25zX2hlYWRzdXBfbW9kYWwiOnsibGFzdFNlZW4iOjE3Njk4NTMwMDUwNTMsInRvdGFsSW1wcmVzc2lvbnMiOjF9LCJub3RpZmljYXRpb25zX3JldGFyZ2V0aW5nX3Vwc2VsbCI6eyJsYXN0U2VlbiI6MTc2OTg1MzE5MDQwMiwidG90YWxJbXByZXNzaW9ucyI6MX19'}]}]}

# MAXIMUM SPEED SETTINGS
MAX_CONTACTS = 50
VERIFICATION_LOOPS = 3
MAX_RETRIES_SAVE = 1  # ULTRA FAST: 1 try only, don't waste time
SCREENSHOT_BATCH_INTERVAL = 300  # 5 minutes

# ULTRA-FAST TIMING
CONTACT_SWITCH_TIME = 300  # Fast contact switching
VIEWER_LOAD_TIME = 400     # Fast snap loading
UI_UPDATE_WAIT = 300        # Fast UI updates
SNAP_TAP_INTERVAL = 150    # Fast tapping
MAX_SNAP_WATCH_TIME = 3000  # Maximum 3 seconds watching snap (force close after)

# Global tracking
screenshot_queue = []
sent_screenshot_hashes = set()  # Track sent screenshots to prevent duplicates
last_screenshot_send = None
session_stats = {
    "total_snaps": 0,
    "total_saved": 0,
    "start_time": None,
    "contacts_processed": []
}


async def send_telegram_message(text):
    """Send text message to Telegram"""
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        data = {
            'chat_id': CHAT_ID,
            'text': text,
            'parse_mode': 'HTML'
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=data) as response:
                return response.status == 200
    except:
        return False


async def send_screenshot_batch():
    """Send all queued screenshots"""
    global screenshot_queue, last_screenshot_send
    
    if not screenshot_queue:
        return
    
    try:
        # Send up to 10 screenshots
        for screenshot_bytes, caption in screenshot_queue[:10]:
            url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
            
            data = aiohttp.FormData()
            data.add_field('chat_id', CHAT_ID)
            data.add_field('caption', caption)
            data.add_field('photo', screenshot_bytes, filename='snap.png', content_type='image/png')
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, data=data) as response:
                    if response.status == 200:
                        pass
                    await asyncio.sleep(0.5)  # Rate limiting
        
        count = min(len(screenshot_queue), 10)
        screenshot_queue = screenshot_queue[10:]
        print(f"📱 Sent {count} screenshots to Telegram")
                    
    except Exception as e:
        print(f"⚠️  Batch send failed: {str(e)[:50]}")
    
    last_screenshot_send = datetime.now()


async def queue_screenshot(screenshot_bytes, contact_name):
    """Queue screenshot for batch sending (prevent duplicates)"""
    global screenshot_queue, last_screenshot_send, sent_screenshot_hashes
    
    # Create hash to detect duplicates
    img_hash = hashlib.md5(screenshot_bytes).hexdigest()
    
    if img_hash in sent_screenshot_hashes:
        print(f"      ⏭️  Duplicate screenshot skipped")
        return
    
    sent_screenshot_hashes.add(img_hash)
    
    timestamp = datetime.now().strftime("%H:%M:%S")
    caption = f"📸 {contact_name} - {timestamp}"
    screenshot_queue.append((screenshot_bytes, caption))
    
    # Check if we should send batch
    now = datetime.now()
    if last_screenshot_send is None:
        last_screenshot_send = now
    
    time_elapsed = (now - last_screenshot_send).total_seconds()
    
    if time_elapsed >= SCREENSHOT_BATCH_INTERVAL or len(screenshot_queue) >= 10:
        await send_screenshot_batch()


async def send_status_update(status_type, **kwargs):
    """Send status update to Telegram"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if status_type == "start":
        text = f"🚀 <b>BOT STARTED</b>\n📅 {now}\n\n🔍 Scanning for new snaps..."
    
    elif status_type == "contact":
        text = (f"👤 <b>Opening: {kwargs['name']}</b>\n"
                f"📊 Contact #{kwargs['number']}\n"
                f"📸 Total Snaps: {session_stats['total_snaps']}\n"
                f"⏰ {now}")
    
    elif status_type == "snap":
        text = (f"📸 <b>Snap #{session_stats['total_snaps']}</b>\n"
                f"👤 From: {kwargs['name']}\n"
                f"📸 Total Snaps: {session_stats['total_snaps']}\n"
                f"⏰ {now}")
    
    elif status_type == "summary":
        duration = (datetime.now() - session_stats['start_time']).total_seconds()
        minutes = int(duration // 60)
        seconds = int(duration % 60)
        
        contacts_list = "\n".join([f"• {name} ({count} snaps)" 
                                   for name, count in session_stats['contacts_processed']])
        
        text = (f"✅ <b>SESSION COMPLETE</b>\n\n"
                f"📊 <b>Statistics:</b>\n"
                f"👥 Contacts: {len(session_stats['contacts_processed'])}\n"
                f"📸 Total Snaps: {session_stats['total_snaps']}\n"
                f"💾 Saved: {session_stats['total_saved']}\n"
                f"⏱️ Duration: {minutes}m {seconds}s\n\n"
                f"<b>Processed:</b>\n{contacts_list}\n\n"
                f"📅 {now}")
    
    await send_telegram_message(text)


async def start_bot():
    print("-------------------------------------------------")
    print("SNAPCHAT BOT - OPTIMIZED VERSION v2")
    print("-------------------------------------------------")
    
    session_stats['start_time'] = datetime.now()
    await send_status_update("start")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu"
            ]
        )
        
        context = await browser.new_context(
            storage_state=SESSION_STORAGE if SESSION_STORAGE else None,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
        )
        
        page = await context.new_page()
        await page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        try:
            print("⏳ Opening Snapchat...")
            await page.goto("https://web.snapchat.com", timeout=60000)
            await page.wait_for_selector("div[role='button']", timeout=15000)
            await page.wait_for_timeout(1500)

            # Quick popup handling
            try:
                await page.keyboard.press("Escape")
                await page.wait_for_timeout(500)
            except:
                pass

            # Process all contacts
            await process_all_contacts(page)
            
            # Send any remaining screenshots
            if screenshot_queue:
                await send_screenshot_batch()
            
            # Send final summary
            await send_status_update("summary")
            
            print(f"\n🎉 Complete! {session_stats['total_snaps']} snaps processed")

        except Exception as e:
            print(f"❌ ERROR: {e}")
            await send_telegram_message(f"❌ <b>ERROR:</b>\n{str(e)[:200]}")
            
        finally:
            await browser.close()


async def process_all_contacts(page):
    """Process all contacts at maximum speed"""
    print("\n🎯 Processing contacts...")
    
    processed_count = 0
    no_snaps_attempts = 0
    max_scroll_attempts = 8
    
    while processed_count < MAX_CONTACTS and no_snaps_attempts < max_scroll_attempts:
        # Find contacts with New Snap
        chat_buttons = page.locator("div.O4POs").filter(has_text="New Snap")
        count = await chat_buttons.count()
        
        if count == 0:
            no_snaps_attempts += 1
            await scroll_chat_list(page, "down")
            await page.wait_for_timeout(300)
            continue
        
        no_snaps_attempts = 0
        chat = chat_buttons.first
        
        try:
            chat_text = await chat.inner_text(timeout=1500)
            contact_name = chat_text.split('\n')[0].strip()
            
            # Skip mobile-only
            if "mobile" in chat_text.lower() and "on mobile" in chat_text.lower():
                await scroll_chat_list(page, "down")
                await page.wait_for_timeout(300)
                continue
            
            processed_count += 1
            print(f"\n✅ #{processed_count}: {contact_name}")
            
            # Send status
            await send_status_update("contact", name=contact_name, number=processed_count)
            
            # Open conversation
            await chat.click(force=True)
            await page.wait_for_timeout(500)
            
            # Process conversation
            snaps_count = await process_conversation(page, contact_name)
            
            if snaps_count > 0:
                session_stats['contacts_processed'].append((contact_name, snaps_count))
            
            # CRITICAL: Return to chat list properly
            print(f"   🔙 Returning to chat list...")
            
            # Press Escape to close conversation
            try:
                await page.keyboard.press("Escape")
                await page.wait_for_timeout(500)
            except:
                pass
            
            # Verify we're back at chat list
            try:
                await page.wait_for_selector("div.O4POs", timeout=2000)
                print(f"   ✅ Back at chat list")
            except:
                # Fallback: click top-left
                await page.mouse.click(100, 100)
                await page.wait_for_timeout(500)
            
            # Extra wait for UI to settle
            await page.wait_for_timeout(CONTACT_SWITCH_TIME)
            
        except Exception as e:
            print(f"⚠️  Error: {str(e)[:50]}")
            # Try to recover
            try:
                await page.keyboard.press("Escape")
                await page.wait_for_timeout(300)
            except:
                pass
            await page.mouse.click(100, 100)
            await page.wait_for_timeout(300)


async def process_conversation(page, contact_name):
    """Process all snaps in a conversation"""
    print(f"   💬 Processing {contact_name}...")
    snaps_count = 0
    no_snaps_count = 0
    
    while no_snaps_count < 6:
        # Find new snaps
        snaps = page.locator("div").filter(has_text="New Snap").filter(has_text="Click to view")
        count = await snaps.count()
        
        if count == 0:
            snaps = page.locator("div").filter(has_text="New Snap")
            count = await snaps.count()
        
        if count > 0:
            snap = snaps.last
            
            # Mobile check
            try:
                snap_text = await snap.inner_text()
                if any(ind in snap_text.lower() for ind in ["mobile app", "open the mobile"]):
                    no_snaps_count += 1
                    await page.wait_for_timeout(300)
                    continue
            except:
                pass
            
            # Process snap
            saved = await save_and_view_snap(page, snap, contact_name)
            if saved:
                snaps_count += 1
                session_stats['total_saved'] += 1
            
            session_stats['total_snaps'] += 1
            no_snaps_count = 0
            await page.wait_for_timeout(UI_UPDATE_WAIT)
            
        else:
            # No more snaps visible
            no_snaps_count += 1
            print(f"   ↑ No snaps visible ({no_snaps_count}/6)")
            await page.wait_for_timeout(500)
    
    print(f"   ✅ Processed {snaps_count} snap(s)")
    return snaps_count


async def save_and_view_snap(page, snap_element, contact_name):
    """ULTRA SIMPLE: Open → Screenshot → Send → Close"""
    try:
        # STEP 1: Open snap
        print(f"      🔥 Opening snap #{session_stats['total_snaps'] + 1}...")
        await snap_element.click(force=True)
        await page.wait_for_timeout(VIEWER_LOAD_TIME)
        
        # STEP 2: Screenshot and send
        try:
            screenshot_bytes = await page.screenshot(type='png', full_page=False)
            await queue_screenshot(screenshot_bytes, contact_name)
            print(f"      📸 Screenshot queued")
        except Exception as e:
            print(f"      ⚠️  Screenshot failed: {str(e)[:30]}")
        
        # STEP 3: Watch and close snap (WITH FORCE TIMEOUT)
        print(f"      👁️  Watching and closing...")
        await watch_snap_fast(page)
        
        # Status update (every 5th snap)
        if session_stats['total_snaps'] % 5 == 0:
            await send_status_update("snap", name=contact_name, saved=False)
        
        return True  # Always return true since we're not saving
        
    except Exception as e:
        print(f"      ❌ Error: {str(e)[:40]}")
        # Force close snap if error
        try:
            await page.keyboard.press("Escape")
            await page.wait_for_timeout(200)
        except:
            pass
        return False


async def watch_snap_fast(page):
    """Watch snap at maximum speed with FORCE TIMEOUT"""
    start_time = asyncio.get_event_loop().time()
    max_time = start_time + (MAX_SNAP_WATCH_TIME / 1000)  # Convert ms to seconds
    
    for i in range(15):  # Max iterations
        # CRITICAL: Check if time limit exceeded
        if asyncio.get_event_loop().time() > max_time:
            print(f"      ⏱️  Timeout - force closing snap")
            try:
                await page.keyboard.press("Escape")
                await page.wait_for_timeout(200)
            except:
                pass
            break
        
        await page.wait_for_timeout(SNAP_TAP_INTERVAL)
        
        # Check if closed (back to chat)
        try:
            if await page.locator("div[contenteditable='true']").is_visible(timeout=100):
                print(f"      ✅ Snap closed naturally")
                break
        except:
            pass
        
        # Tap to advance/close
        try:
            viewport = page.viewport_size
            if viewport:
                # Tap right side to advance
                await page.mouse.click(viewport['width'] * 0.85, viewport['height'] * 0.5)
        except:
            break
    
    # Final force close if still open
    try:
        if not await page.locator("div[contenteditable='true']").is_visible(timeout=100):
            print(f"      🔒 Force closing with Escape")
            await page.keyboard.press("Escape")
            await page.wait_for_timeout(200)
    except:
        pass
    
    await page.wait_for_timeout(150)


async def scroll_chat_list(page, direction="down"):
    """Scroll chat list"""
    await page.mouse.move(150, 400)
    await page.mouse.wheel(0, 400 if direction == "down" else -400)
    await page.wait_for_timeout(500)


if __name__ == "__main__":
    asyncio.run(start_bot())

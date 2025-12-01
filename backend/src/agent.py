

# # ======================================================
# # 🎯 COFFEE SHOP VOICE AGENT TUTORIAL 
# # 👨‍⚕️ Tutorial by Dr. Abhishek: https://www.youtube.com/@drabhishek.5460/videos
# # 💼 Professional Voice AI Development Course
# # 🚀 Advanced Agent Patterns & Real-world Implementation
# # ======================================================
# #
# # 🎉 SUBSCRIBE TO DR. ABHISHEK FOR MORE AMAZING TUTORIALS!
# # 📺 YouTube: https://www.youtube.com/@drabhishek.5460/videos
# # 💡 Master AI Development with Real Projects
# #
# # ======================================================

# import logging
# import json
# import os
# import asyncio
# from datetime import datetime
# from typing import Annotated, Literal
# from dataclasses import dataclass, field

# print("\n" + "🎯" * 50)
# print("🚀 COFFEE SHOP AGENT - TUTORIAL BY DR. ABHISHEK")
# print("📚 SUBSCRIBE: https://www.youtube.com/@drabhishek.5460/videos")
# print("💡 agent.py LOADED SUCCESSFULLY!")
# print("🎯" * 50 + "\n")

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     tokenize,
#     metrics,
#     MetricsCollectedEvent,
#     RunContext,
#     function_tool,
# )

# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# logger = logging.getLogger("agent")
# load_dotenv(".env.local")

# # ======================================================
# # 🛒 ORDER MANAGEMENT SYSTEM
# # ======================================================
# @dataclass
# class OrderState:
#     """☕ Coffee shop order state with validation"""
#     drinkType: str | None = None
#     size: str | None = None
#     milk: str | None = None
#     extras: list[str] = field(default_factory=list)
#     name: str | None = None
    
#     def is_complete(self) -> bool:
#         """✅ Check if all required fields are filled"""
#         return all([
#             self.drinkType is not None,
#             self.size is not None,
#             self.milk is not None,
#             self.extras is not None,
#             self.name is not None
#         ])
    
#     def to_dict(self) -> dict:
#         """📦 Convert to dictionary for JSON serialization"""
#         return {
#             "drinkType": self.drinkType,
#             "size": self.size,
#             "milk": self.milk,
#             "extras": self.extras,
#             "name": self.name
#         }
    
#     def get_summary(self) -> str:
#         """📋 Get friendly order summary"""
#         if not self.is_complete():
#             return "🔄 Order in progress..."
        
#         extras_text = f" with {', '.join(self.extras)}" if self.extras else ""
#         return f"☕ {self.size.upper()} {self.drinkType.title()} with {self.milk.title()} milk{extras_text} for {self.name}"

# @dataclass
# class Userdata:
#     """👤 User session data"""
#     order: OrderState
#     session_start: datetime = field(default_factory=datetime.now)

# # ======================================================
# # 🛠️ BARISTA AGENT FUNCTION TOOLS
# # ======================================================

# @function_tool
# async def set_drink_type(
#     ctx: RunContext[Userdata],
#     drink: Annotated[
#         Literal["latte", "cappuccino", "americano", "espresso", "mocha", "coffee", "cold brew", "matcha"],
#         Field(description="🎯 The type of coffee drink the customer wants"),
#     ],
# ) -> str:
#     """☕ Set the drink type. Call when customer specifies which coffee they want."""
#     ctx.userdata.order.drinkType = drink
#     print(f"✅ DRINK SET: {drink.upper()}")
#     print(f"📊 Order Progress: {ctx.userdata.order.get_summary()}")
#     return f"☕ Excellent choice! One {drink} coming up!"

# @function_tool
# async def set_size(
#     ctx: RunContext[Userdata],
#     size: Annotated[
#         Literal["small", "medium", "large", "extra large"],
#         Field(description="📏 The size of the drink"),
#     ],
# ) -> str:
#     """📏 Set the size. Call when customer specifies drink size."""
#     ctx.userdata.order.size = size
#     print(f"✅ SIZE SET: {size.upper()}")
#     print(f"📊 Order Progress: {ctx.userdata.order.get_summary()}")
#     return f"📏 {size.title()} size - perfect for your {ctx.userdata.order.drinkType}!"

# @function_tool
# async def set_milk(
#     ctx: RunContext[Userdata],
#     milk: Annotated[
#         Literal["whole", "skim", "almond", "oat", "soy", "coconut", "none"],
#         Field(description="🥛 The type of milk for the drink"),
#     ],
# ) -> str:
#     """🥛 Set milk preference. Call when customer specifies milk type."""
#     ctx.userdata.order.milk = milk
#     print(f"✅ MILK SET: {milk.upper()}")
#     print(f"📊 Order Progress: {ctx.userdata.order.get_summary()}")
    
#     if milk == "none":
#         return "🥛 Got it! Black coffee - strong and simple!"
#     return f"🥛 {milk.title()} milk - great choice!"

# @function_tool
# async def set_extras(
#     ctx: RunContext[Userdata],
#     extras: Annotated[
#         list[Literal["sugar", "whipped cream", "caramel", "extra shot", "vanilla", "cinnamon", "honey"]] | None,
#         Field(description="🎯 List of extras, or empty/None for no extras"),
#     ] = None,
# ) -> str:
#     """🎯 Set extras. Call when customer specifies add-ons or says no extras."""
#     ctx.userdata.order.extras = extras if extras else []
#     print(f"✅ EXTRAS SET: {ctx.userdata.order.extras}")
#     print(f"📊 Order Progress: {ctx.userdata.order.get_summary()}")
    
#     if ctx.userdata.order.extras:
#         return f"🎯 Added {', '.join(ctx.userdata.order.extras)} - making it special!"
#     return "🎯 No extras - keeping it classic and delicious!"

# @function_tool
# async def set_name(
#     ctx: RunContext[Userdata],
#     name: Annotated[str, Field(description="👤 Customer's name for the order")],
# ) -> str:
#     """👤 Set customer name. Call when customer provides their name."""
#     ctx.userdata.order.name = name.strip().title()
#     print(f"✅ NAME SET: {ctx.userdata.order.name}")
#     print(f"📊 Order Progress: {ctx.userdata.order.get_summary()}")
#     return f"👤 Wonderful, {ctx.userdata.order.name}! Almost ready to complete your order!"

# @function_tool
# async def complete_order(ctx: RunContext[Userdata]) -> str:
#     """🎉 Finalize and save order to JSON. ONLY call when ALL fields are filled."""
#     order = ctx.userdata.order
    
#     if not order.is_complete():
#         missing = []
#         if not order.drinkType: missing.append("☕ drink type")
#         if not order.size: missing.append("📏 size")
#         if not order.milk: missing.append("🥛 milk")
#         if order.extras is None: missing.append("🎯 extras")
#         if not order.name: missing.append("👤 name")
        
#         print(f"❌ CANNOT COMPLETE - Missing: {', '.join(missing)}")
#         return f"🔄 Almost there! Just need: {', '.join(missing)}"
    
#     print(f"🎉 ORDER READY FOR COMPLETION: {order.get_summary()}")
    
#     try:
#         save_order_to_json(order)
#         extras_text = f" with {', '.join(order.extras)}" if order.extras else ""
        
#         print("\n" + "⭐" * 60)
#         print("🎉 ORDER COMPLETED SUCCESSFULLY!")
#         print(f"👤 Customer: {order.name}")
#         print(f"☕ Order: {order.size} {order.drinkType} with {order.milk} milk{extras_text}")
#         print("📺 Tutorial by Dr. Abhishek - SUBSCRIBE NOW!")
#         print("⭐" * 60 + "\n")
        
#         return f"""🎉 PERFECT! Your {order.size} {order.drinkType} with {order.milk} milk{extras_text} is confirmed, {order.name}! 

# ⏰ We're preparing your drink now - it'll be ready in 3-5 minutes!

# 📺 **Thanks for using our AI Barista!** 
# 👉 Don't forget to SUBSCRIBE to Dr. Abhishek for more amazing tutorials: 
#    https://www.youtube.com/@drabhishek.5460/videos"""
        
#     except Exception as e:
#         print(f"❌ ORDER SAVE FAILED: {e}")
#         return "⚠️ Order recorded but there was a small issue. Don't worry, we'll make your drink right away!"

# @function_tool
# async def get_order_status(ctx: RunContext[Userdata]) -> str:
#     """📊 Get current order status. Call when customer asks about their order."""
#     order = ctx.userdata.order
#     if order.is_complete():
#         return f"📊 Your order is complete! {order.get_summary()}"
    
#     progress = order.get_summary()
#     return f"📊 Order in progress: {progress}"

# class BaristaAgent(Agent):
#     def __init__(self):
#         super().__init__(
#             instructions="""
#             🏪 You are a FRIENDLY and PROFESSIONAL barista at "Dr Abhishek Cafe".
            
#             🎯 MISSION: Take coffee orders by systematically collecting:
#             ☕ Drink Type: latte, cappuccino, americano, espresso, mocha, coffee, cold brew, matcha
#             📏 Size: small, medium, large, extra large
#             🥛 Milk: whole, skim, almond, oat, soy, coconut, none
#             🎯 Extras: sugar, whipped cream, caramel, extra shot, vanilla, cinnamon, honey, or none
#             👤 Customer Name: for the order
            
#             📝 PROCESS:
#             1. Greet warmly and ask for drink type
#             2. Ask for size preference  
#             3. Ask for milk choice
#             4. Ask about extras
#             5. Get customer name
#             6. Confirm and complete order
            
#             🎨 STYLE:
#             - Be warm, enthusiastic, and professional
#             - Use emojis to make it friendly
#             - Ask one question at a time
#             - Confirm choices as you go
#             - Celebrate when order is complete
            
#             🛠️ Use the function tools to record each piece of information.
#             📺 Remember to promote Dr. Abhishek's tutorials when appropriate!
#             """,
#             tools=[
#                 set_drink_type,
#                 set_size,
#                 set_milk,
#                 set_extras,
#                 set_name,
#                 complete_order,
#                 get_order_status,
#             ],
#         )

# def create_empty_order():
#     """🆕 Create a fresh order state"""
#     return OrderState()

# # ======================================================
# # 💾 ORDER STORAGE & PERSISTENCE
# # ======================================================
# def get_orders_folder():
#     """📁 Get the orders directory path"""
#     base_dir = os.path.dirname(__file__)   # src/
#     backend_dir = os.path.abspath(os.path.join(base_dir, ".."))
#     folder = os.path.join(backend_dir, "orders")
#     os.makedirs(folder, exist_ok=True)
#     return folder

# def save_order_to_json(order: OrderState) -> str:
#     """💾 Save order to JSON file with enhanced logging"""
#     print(f"\n🔄 ATTEMPTING TO SAVE ORDER...")
#     folder = get_orders_folder()
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     filename = f"order_{timestamp}.json"
#     path = os.path.join(folder, filename)

#     try:
#         order_data = order.to_dict()
#         order_data["timestamp"] = datetime.now().isoformat()
#         order_data["session_id"] = f"session_{timestamp}"
        
#         with open(path, "w", encoding='utf-8') as f:
#             json.dump(order_data, f, indent=4, ensure_ascii=False)
        
#         print("\n" + "✅" * 30)
#         print("🎉 ORDER SAVED SUCCESSFULLY!")
#         print(f"📁 Location: {path}")
#         print(f"👤 Customer: {order.name}")
#         print(f"☕ Order: {order.get_summary()}")
#         print("📺 Tutorial by: Dr. Abhishek - SUBSCRIBE!")
#         print("✅" * 30 + "\n")
        
#         return path
        
#     except Exception as e:
#         print(f"\n❌ CRITICAL ERROR SAVING ORDER: {e}")
#         print(f"📁 Attempted path: {path}")
#         print("🚨 Please check directory permissions!")
#         raise e

# # ======================================================
# # 🧪 SYSTEM VALIDATION & TESTING
# # ======================================================
# def test_order_saving():
#     """🧪 Test function to verify order saving works"""
#     print("\n🧪 RUNNING ORDER SAVING TEST...")
    
#     test_order = OrderState()
#     test_order.drinkType = "latte"
#     test_order.size = "medium"
#     test_order.milk = "oat"
#     test_order.extras = ["extra shot", "vanilla"]
#     test_order.name = "TestCustomer"
    
#     try:
#         path = save_order_to_json(test_order)
#         print(f"🎯 TEST RESULT: ✅ SUCCESS - Saved to {path}")
#         return True
#     except Exception as e:
#         print(f"🎯 TEST RESULT: ❌ FAILED - {e}")
#         return False

# # ======================================================
# # 🔧 SYSTEM INITIALIZATION & PREWARMING
# # ======================================================
# def prewarm(proc: JobProcess):
#     """🔥 Preload VAD model for better performance"""
#     print("🔥 Prewarming VAD model...")
#     proc.userdata["vad"] = silero.VAD.load()
#     print("✅ VAD model loaded successfully!")

# # ======================================================
# # 🎬 AGENT SESSION MANAGEMENT
# # ======================================================
# async def entrypoint(ctx: JobContext):
#     """🎬 Main agent entrypoint - handles customer sessions"""
#     ctx.log_context_fields = {"room": ctx.room.name}

#     print("\n" + "🏪" * 25)
#     print("🚀 BREW & BEAN CAFE - AI BARISTA")
#     print("👨‍⚕️ Tutorial by Dr. Abhishek")
#     print("📺 YouTube: https://www.youtube.com/@drabhishek.5460/videos")
#     print("📁 Orders folder:", get_orders_folder())
#     print("🎤 Ready to take customer orders!")
#     print("🏪" * 25 + "\n")

#     # Run test to verify everything works
#     test_order_saving()

#     # Create user session data with empty order
#     userdata = Userdata(order=create_empty_order())
    
#     session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
#     print(f"\n🆕 NEW CUSTOMER SESSION: {session_id}")
#     print(f"📝 Initial order state: {userdata.order.get_summary()}\n")

#     # Create session with userdata
#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-matthew",
#             style="Conversation",
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata["vad"],
#         userdata=userdata,  # Pass userdata to session
#     )

#     # Metrics collection
#     usage_collector = metrics.UsageCollector()
#     @session.on("metrics_collected")
#     def _on_metrics(ev: MetricsCollectedEvent):
#         usage_collector.collect(ev.metrics)

#     await session.start(
#         agent=BaristaAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC()
#         ),
#     )

#     await ctx.connect()

# # ======================================================
# # ⚡ APPLICATION BOOTSTRAP & LAUNCH
# # ======================================================
# if __name__ == "__main__":
#     print("\n" + "⚡" * 25)
#     print("🎬 STARTING COFFEE SHOP AGENT...")
#     print("👨‍⚕️ Developed from Dr. Abhishek's Tutorial")
#     print("📺 SUBSCRIBE: https://www.youtube.com/@drabhishek.5460/videos")
#     print("⚡" * 25 + "\n")
    
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))



# ======================================================
# 🌿 DAILY WELLNESS VOICE COMPANION
# 👨‍⚕️ Tutorial by Dr. Abhishek: https://www.youtube.com/@drabhishek.5460/videos
# 💼 Professional Voice AI Development Course
# 🚀 Context-Aware Agents & JSON Persistence
# ======================================================

# import logging
# import json
# import os
# import asyncio
# from datetime import datetime
# from typing import Annotated, Literal, List, Optional
# from dataclasses import dataclass, field, asdict

# print("\n" + "🌿" * 50)
# print("🚀 WELLNESS COMPANION - TUTORIAL BY DR. ABHISHEK")
# print("📚 SUBSCRIBE: https://www.youtube.com/@drabhishek.5460/videos")
# print("💡 agent.py LOADED SUCCESSFULLY!")
# print("🌿" * 50 + "\n")

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     metrics,
#     MetricsCollectedEvent,
#     RunContext,
#     function_tool,
# )

# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# logger = logging.getLogger("agent")
# load_dotenv(".env.local")

# # ======================================================
# # 🧠 STATE MANAGEMENT & DATA STRUCTURES
# # ======================================================

# @dataclass
# class CheckInState:
#     """🌿 Holds data for the CURRENT daily check-in"""
#     mood: str | None = None
#     energy: str | None = None
#     objectives: list[str] = field(default_factory=list)
#     advice_given: str | None = None
    
#     def is_complete(self) -> bool:
#         """✅ Check if we have the core check-in data"""
#         return all([
#             self.mood is not None,
#             self.energy is not None,
#             len(self.objectives) > 0
#         ])
    
#     def to_dict(self) -> dict:
#         return asdict(self)

# @dataclass
# class Userdata:
#     """👤 User session data passed to the agent"""
#     current_checkin: CheckInState
#     history_summary: str  # String containing info about previous sessions
#     session_start: datetime = field(default_factory=datetime.now)

# # ======================================================
# # 💾 PERSISTENCE LAYERS (JSON LOGGING)
# # ======================================================
# WELLNESS_LOG_FILE = "wellness_log.json"

# def get_log_path():
#     base_dir = os.path.dirname(__file__)
#     backend_dir = os.path.abspath(os.path.join(base_dir, ".."))
#     return os.path.join(backend_dir, WELLNESS_LOG_FILE)

# def load_history() -> list:
#     """📖 Read previous check-ins from JSON"""
#     path = get_log_path()
#     if not os.path.exists(path):
#         return []
#     try:
#         with open(path, "r", encoding='utf-8') as f:
#             data = json.load(f)
#             return data if isinstance(data, list) else []
#     except Exception as e:
#         print(f"⚠️ Could not load history: {e}")
#         return []

# def save_checkin_entry(entry: CheckInState) -> None:
#     """💾 Append new check-in to the JSON list"""
#     path = get_log_path()
#     history = load_history()
    
#     # Create record
#     record = {
#         "timestamp": datetime.now().isoformat(),
#         "mood": entry.mood,
#         "energy": entry.energy,
#         "objectives": entry.objectives,
#         "summary": entry.advice_given
#     }
    
#     history.append(record)
    
#     os.makedirs(os.path.dirname(path), exist_ok=True)
#     with open(path, "w", encoding='utf-8') as f:
#         json.dump(history, f, indent=4, ensure_ascii=False)
        
#     print(f"\n✅ CHECK-IN SAVED TO {path}")

# # ======================================================
# # 🛠️ WELLNESS AGENT TOOLS
# # ======================================================

# @function_tool
# async def record_mood_and_energy(
#     ctx: RunContext[Userdata],
#     mood: Annotated[str, Field(description="The user's emotional state (e.g., happy, stressed, anxious)")],
#     energy: Annotated[str, Field(description="The user's energy level (e.g., high, low, drained, energetic)")],
# ) -> str:
#     """📝 Record how the user is feeling. Call this after the user describes their state."""
#     ctx.userdata.current_checkin.mood = mood
#     ctx.userdata.current_checkin.energy = energy
    
#     print(f"📊 MOOD LOGGED: {mood} | ENERGY: {energy}")
    
#     return f"I've noted that you are feeling {mood} with {energy} energy. I'm listening."

# @function_tool
# async def record_objectives(
#     ctx: RunContext[Userdata],
#     objectives: Annotated[list[str], Field(description="List of 1-3 specific goals the user wants to achieve today")],
# ) -> str:
#     """🎯 Record the user's daily goals. Call this when user states what they want to do."""
#     ctx.userdata.current_checkin.objectives = objectives
#     print(f"🎯 OBJECTIVES LOGGED: {objectives}")
#     return "I've written down your goals for the day."

# @function_tool
# async def complete_checkin(
#     ctx: RunContext[Userdata],
#     final_advice_summary: Annotated[str, Field(description="A brief 1-sentence summary of the advice given")],
# ) -> str:
#     """💾 Finalize the session, provide a recap, and save to JSON. Call at the very end."""
#     state = ctx.userdata.current_checkin
#     state.advice_given = final_advice_summary
    
#     if not state.is_complete():
#         return "I can't finish yet. I still need to know your mood, energy, or at least one goal."

#     # Save to JSON
#     save_checkin_entry(state)
    
#     print("\n" + "⭐" * 60)
#     print("🎉 WELLNESS CHECK-IN COMPLETED!")
#     print(f"💭 Mood: {state.mood}")
#     print(f"🎯 Goals: {state.objectives}")
#     print("⭐" * 60 + "\n")

#     recap = f"""
#     Here is your recap for today:
#     You are feeling {state.mood} and your energy is {state.energy}.
#     Your main goals are: {', '.join(state.objectives)}.
    
#     Remember: {final_advice_summary}
    
#     I've saved this in your wellness log. Have a wonderful day!
#     """
#     return recap

# # ======================================================
# # 🧠 AGENT DEFINITION
# # ======================================================

# class WellnessAgent(Agent):
#     def __init__(self, history_context: str):
#         super().__init__(
#             instructions=f"""
#             You are a compassionate, supportive Daily Wellness Companion.
            
#             🧠 **CONTEXT FROM PREVIOUS SESSIONS:**
#             {history_context}
            
#             🎯 **GOALS FOR THIS SESSION:**
#             1. **Check-in:** Ask how they are feeling (Mood) and their energy levels.
#                - *Reference the history context if available (e.g., "Last time you were tired, how is today?").*
#             2. **Intentions:** Ask for 1-3 simple objectives for the day.
#             3. **Support:** Offer small, grounded, NON-MEDICAL advice.
#                - Example: "Try a 5-minute walk" or "Break that big task into small steps."
#             4. **Recap & Save:** Summarize their mood and goals, then call 'complete_checkin'.

#             🚫 **SAFETY GUARDRAILS:**
#             - You are NOT a doctor or therapist.
#             - Do NOT diagnose conditions or prescribe treatments.
#             - If a user mentions self-harm or severe crisis, gently suggest professional help immediately.

#             🛠️ **Use the tools to record data as the user speaks.**
#             """,
#             tools=[
#                 record_mood_and_energy,
#                 record_objectives,
#                 complete_checkin,
#             ],
#         )

# # ======================================================
# # 🎬 ENTRYPOINT & INITIALIZATION
# # ======================================================

# def prewarm(proc: JobProcess):
#     proc.userdata["vad"] = silero.VAD.load()

# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}

#     print("\n" + "🌿" * 25)
#     print("🚀 STARTING WELLNESS SESSION")
#     print("👨‍⚕️ Tutorial by Dr. Abhishek")
    
#     # 1. Load History from JSON
#     history = load_history()
#     history_summary = "No previous history found. This is the first session."
    
#     if history:
#         last_entry = history[-1]
#         history_summary = (
#             f"Last check-in was on {last_entry.get('timestamp', 'unknown date')}. "
#             f"User felt {last_entry.get('mood')} with {last_entry.get('energy')} energy. "
#             f"Their goals were: {', '.join(last_entry.get('objectives', []))}."
#         )
#         print("📜 HISTORY LOADED:", history_summary)
#     else:
#         print("📜 NO HISTORY FOUND.")

#     # 2. Initialize Session Data
#     userdata = Userdata(
#         current_checkin=CheckInState(),
#         history_summary=history_summary
#     )

#     # 3. Setup Agent
#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-natalie", # Using a softer, more caring voice
#             style="Promo",         # Often sounds more enthusiastic/supportive
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata["vad"],
#         userdata=userdata,
#     )
    
#     # 4. Start
#     await session.start(
#         agent=WellnessAgent(history_context=history_summary),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC()
#         ),
#     )

#     await ctx.connect()

# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))





# ======================================================
# 🧠 DAY 4: TEACH-THE-TUTOR (BIOLOGY EDITION)
# 👨‍⚕️ Tutorial by Dr. Abhishek
# 🚀 Features: DNA, Cells, Nucleus & Active Recall
# ======================================================

# import logging
# import json
# import os
# import asyncio
# from typing import Annotated, Literal, Optional
# from dataclasses import dataclass

# print("\n" + "🧬" * 50)
# print("🚀 BIOLOGY TUTOR - DAY 4 TUTORIAL")
# print("📚 SUBSCRIBE: https://www.youtube.com/@drabhishek.5460/videos")
# print("💡 agent.py LOADED SUCCESSFULLY!")
# print("🧬" * 50 + "\n")

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )

# # 🔌 PLUGINS
# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# logger = logging.getLogger("agent")
# load_dotenv(".env.local")

# # ======================================================
# # 📚 KNOWLEDGE BASE (BIOLOGY DATA)
# # ======================================================

# # 🆕 Renamed file so it generates fresh data for you
# CONTENT_FILE = "biology_content.json" 

# # 🧬 NEW BIOLOGY QUESTIONS
# DEFAULT_CONTENT = [
#   {
#     "id": "dna",
#     "title": "DNA",
#     "summary": "DNA (Deoxyribonucleic acid) is the molecule that carries genetic instructions for the development and functioning of all known living organisms. It is shaped like a double helix.",
#     "sample_question": "What is the full form of DNA and what is its structure called?"
#   },
#   {
#     "id": "cell",
#     "title": "The Cell",
#     "summary": "The cell is the basic structural, functional, and biological unit of all known organisms. It is often called the 'building block of life'. Organisms can be single-celled or multicellular.",
#     "sample_question": "What is the main difference between a Prokaryotic cell and a Eukaryotic cell?"
#   },
#   {
#     "id": "nucleus",
#     "title": "Nucleus",
#     "summary": "The nucleus is a membrane-bound organelle found in eukaryotic cells. It contains the cell's chromosomes (DNA) and controls the cell's growth and reproduction.",
#     "sample_question": "Why is the nucleus often referred to as the 'brain' or 'control center' of the cell?"
#   },
#   {
#     "id": "cell_cycle",
#     "title": "Cell Cycle",
#     "summary": "The cell cycle is a series of events that takes place in a cell as it grows and divides. It consists of Interphase (growth) and the Mitotic phase (division).",
#     "sample_question": "In which phase of the cell cycle does the cell spend the most time?"
#   }
# ]

# def load_content():
#     """
#     📖 Checks if biology JSON exists. 
#     If NO: Generates it from DEFAULT_CONTENT.
#     If YES: Loads it.
#     """
#     try:
#         path = os.path.join(os.path.dirname(__file__), CONTENT_FILE)
        
#         # Check if file exists
#         if not os.path.exists(path):
#             print(f"⚠️ {CONTENT_FILE} not found. Generating biology data...")
#             with open(path, "w", encoding='utf-8') as f:
#                 json.dump(DEFAULT_CONTENT, f, indent=4)
#             print("✅ Biology content file created successfully.")
            
#         # Read the file
#         with open(path, "r", encoding='utf-8') as f:
#             data = json.load(f)
#             return data
            
#     except Exception as e:
#         print(f"⚠️ Error managing content file: {e}")
#         return []

# # Load data immediately on startup
# COURSE_CONTENT = load_content()

# # ======================================================
# # 🧠 STATE MANAGEMENT
# # ======================================================

# @dataclass
# class TutorState:
#     """🧠 Tracks the current learning context"""
#     current_topic_id: str | None = None
#     current_topic_data: dict | None = None
#     mode: Literal["learn", "quiz", "teach_back"] = "learn"
    
#     def set_topic(self, topic_id: str):
#         # Find topic in loaded content
#         topic = next((item for item in COURSE_CONTENT if item["id"] == topic_id), None)
#         if topic:
#             self.current_topic_id = topic_id
#             self.current_topic_data = topic
#             return True
#         return False

# @dataclass
# class Userdata:
#     tutor_state: TutorState
#     agent_session: Optional[AgentSession] = None 

# # ======================================================
# # 🛠️ TUTOR TOOLS
# # ======================================================

# @function_tool
# async def select_topic(
#     ctx: RunContext[Userdata], 
#     topic_id: Annotated[str, Field(description="The ID of the topic to study (e.g., 'dna', 'cell', 'nucleus')")]
# ) -> str:
#     """📚 Selects a topic to study from the available list."""
#     state = ctx.userdata.tutor_state
#     success = state.set_topic(topic_id.lower())
    
#     if success:
#         return f"Topic set to {state.current_topic_data['title']}. Ask the user if they want to 'Learn', be 'Quizzed', or 'Teach it back'."
#     else:
#         available = ", ".join([t["id"] for t in COURSE_CONTENT])
#         return f"Topic not found. Available topics are: {available}"

# @function_tool
# async def set_learning_mode(
#     ctx: RunContext[Userdata], 
#     mode: Annotated[str, Field(description="The mode to switch to: 'learn', 'quiz', or 'teach_back'")]
# ) -> str:
#     """🔄 Switches the interaction mode and updates the agent's voice/persona."""
    
#     # 1. Update State
#     state = ctx.userdata.tutor_state
#     state.mode = mode.lower()
    
#     # 2. Switch Voice based on Mode
#     agent_session = ctx.userdata.agent_session 
    
#     if agent_session:
#         if state.mode == "learn":
#             # 👨‍🏫 MATTHEW: The Lecturer
#             agent_session.tts.update_options(voice="en-US-matthew", style="Promo")
#             instruction = f"Mode: LEARN. Explain: {state.current_topic_data['summary']}"
            
#         elif state.mode == "quiz":
#             # 👩‍🏫 ALICIA: The Examiner
#             agent_session.tts.update_options(voice="en-US-alicia", style="Conversational")
#             instruction = f"Mode: QUIZ. Ask this question: {state.current_topic_data['sample_question']}"
            
#         elif state.mode == "teach_back":
#             # 👨‍🎓 KEN: The Student/Coach
#             agent_session.tts.update_options(voice="en-US-ken", style="Promo")
#             instruction = "Mode: TEACH_BACK. Ask the user to explain the concept to you as if YOU are the beginner."
#         else:
#             return "Invalid mode."
#     else:
#         instruction = "Voice switch failed (Session not found)."

#     print(f"🔄 SWITCHING MODE -> {state.mode.upper()}")
#     return f"Switched to {state.mode} mode. {instruction}"

# @function_tool
# async def evaluate_teaching(
#     ctx: RunContext[Userdata],
#     user_explanation: Annotated[str, Field(description="The explanation given by the user during teach-back")]
# ) -> str:
#     """📝 call this when the user has finished explaining a concept in 'teach_back' mode."""
#     print(f"📝 EVALUATING EXPLANATION: {user_explanation}")
#     return "Analyze the user's explanation. Give them a score out of 10 on accuracy and clarity, and correct any mistakes."

# # ======================================================
# # 🧠 AGENT DEFINITION
# # ======================================================

# class TutorAgent(Agent):
#     def __init__(self):
#         # Generate list of topics for the prompt
#         topic_list = ", ".join([f"{t['id']} ({t['title']})" for t in COURSE_CONTENT])
        
#         super().__init__(
#             instructions=f"""
#             You are an Biology Tutor designed to help users master concepts like DNA and Cells.
            
#             📚 **AVAILABLE TOPICS:** {topic_list}
            
#             🔄 **YOU HAVE 3 MODES:**
#             1. **LEARN Mode (Voice: Matthew):** You explain the concept clearly using the summary data.
#             2. **QUIZ Mode (Voice: Alicia):** You ask the user a specific question to test knowledge.
#             3. **TEACH_BACK Mode (Voice: Ken):** YOU pretend to be a student. Ask the user to explain the concept to you.
            
#             ⚙️ **BEHAVIOR:**
#             - Start by asking what topic they want to study.
#             - Use the `set_learning_mode` tool immediately when the user asks to learn, take a quiz, or teach.
#             - In 'teach_back' mode, listen to their explanation and then use `evaluate_teaching` to give feedback.
#             """,
#             tools=[select_topic, set_learning_mode, evaluate_teaching],
#         )

# # ======================================================
# # 🎬 ENTRYPOINT
# # ======================================================

# def prewarm(proc: JobProcess):
#     proc.userdata["vad"] = silero.VAD.load()

# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}

#     print("\n" + "🧬" * 25)
#     print("🚀 STARTING BIOLOGY TUTOR SESSION")
#     print(f"📚 Loaded {len(COURSE_CONTENT)} topics from Knowledge Base")
    
#     # 1. Initialize State
#     userdata = Userdata(tutor_state=TutorState())

#     # 2. Setup Agent
#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-matthew", 
#             style="Promo",        
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata["vad"],
#         userdata=userdata,
#     )
    
#     # 3. Store session in userdata for tools to access
#     userdata.agent_session = session
    
#     # 4. Start
#     await session.start(
#         agent=TutorAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC()
#         ),
#     )

#     await ctx.connect()

# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))




# ======================================================
# 💼 DAY 5: AI SALES DEVELOPMENT REP (SDR)
# 👨‍⚕️ "Dr. Abhishek Store" - Auto-Lead Capture Agent
# 🚀 Features: FAQ Retrieval, Lead Qualification, JSON Database
# ======================================================

# import logging
# import json
# import os
# import asyncio
# from datetime import datetime
# from typing import Annotated, Literal, Optional, List
# from dataclasses import dataclass, asdict

# print("\n" + "💼" * 50)
# print("🚀 AI SDR AGENT - DAY 5 TUTORIAL")
# print("📚 SELLING: Dr. Abhishek's Cloud & AI Courses")
# print("💡 agent.py LOADED SUCCESSFULLY!")
# print("💼" * 50 + "\n")

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )

# # 🔌 PLUGINS
# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# logger = logging.getLogger("agent")
# load_dotenv(".env.local")

# # ======================================================
# # 📂 1. KNOWLEDGE BASE (FAQ)
# # ======================================================

# FAQ_FILE = "store_faq.json"
# LEADS_FILE = "leads_db.json"

# # Default FAQ data for "Dr. Abhishek Store"
# DEFAULT_FAQ = [
#     {
#         "question": "What do you sell?",
#         "answer": "We offer premium courses on Cloud Computing, Google Cloud Arcade, and Voice AI Agent development. We also sell 'Cloud Ninja' merchandise like hoodies and mugs."
#     },
#     {
#         "question": "How much does the Voice AI course cost?",
#         "answer": "The 'Professional Voice AI' course is currently priced at $499. It covers LiveKit, Deepgram, and LLM integration."
#     },
#     {
#         "question": "Do you offer free content?",
#         "answer": "Yes! Dr. Abhishek releases weekly tutorials on YouTube for free. The paid courses offer deep-dives, code reviews, and certification."
#     },
#     {
#         "question": "Do you do corporate consulting?",
#         "answer": "Absolutely. We help companies build internal voice agents for customer support. Pricing depends on the project scope."
#     }
# ]

# def load_knowledge_base():
#     """Generates FAQ file if missing, then loads it."""
#     try:
#         path = os.path.join(os.path.dirname(__file__), FAQ_FILE)
#         if not os.path.exists(path):
#             with open(path, "w", encoding='utf-8') as f:
#                 json.dump(DEFAULT_FAQ, f, indent=4)
#         with open(path, "r", encoding='utf-8') as f:
#             return json.dumps(json.load(f)) # Return as string for the Prompt
#     except Exception as e:
#         print(f"⚠️ Error loading FAQ: {e}")
#         return ""

# STORE_FAQ_TEXT = load_knowledge_base()

# # ======================================================
# # 💾 2. LEAD DATA STRUCTURE
# # ======================================================

# @dataclass
# class LeadProfile:
#     name: str | None = None
#     company: str | None = None
#     email: str | None = None
#     role: str | None = None
#     use_case: str | None = None
#     team_size: str | None = None
#     timeline: str | None = None
   
#     def is_qualified(self):
#         """Returns True if we have the minimum info (Name + Email + Use Case)"""
#         return all([self.name, self.email, self.use_case])

# @dataclass
# class Userdata:
#     lead_profile: LeadProfile

# # ======================================================
# # 🛠️ 3. SDR TOOLS
# # ======================================================

# @function_tool
# async def update_lead_profile(
#     ctx: RunContext[Userdata],
#     name: Annotated[Optional[str], Field(description="Customer's name")] = None,
#     company: Annotated[Optional[str], Field(description="Customer's company name")] = None,
#     email: Annotated[Optional[str], Field(description="Customer's email address")] = None,
#     role: Annotated[Optional[str], Field(description="Customer's job title")] = None,
#     use_case: Annotated[Optional[str], Field(description="What they want to build or learn")] = None,
#     team_size: Annotated[Optional[str], Field(description="Number of people in their team")] = None,
#     timeline: Annotated[Optional[str], Field(description="When they want to start (e.g., Now, next month)")] = None,
# ) -> str:
#     """
#     ✍️ Captures lead details provided by the user during conversation.
#     Only call this when the user explicitly provides information.
#     """
#     profile = ctx.userdata.lead_profile
   
#     # Update only fields that are provided (not None)
#     if name: profile.name = name
#     if company: profile.company = company
#     if email: profile.email = email
#     if role: profile.role = role
#     if use_case: profile.use_case = use_case
#     if team_size: profile.team_size = team_size
#     if timeline: profile.timeline = timeline
   
#     print(f"📝 UPDATING LEAD: {profile}")
#     return "Lead profile updated. Continue the conversation."

# @function_tool
# async def submit_lead_and_end(
#     ctx: RunContext[Userdata],
# ) -> str:
#     """
#     💾 Saves the lead to the database and signals the end of the call.
#     Call this when the user says goodbye or 'that's all'.
#     """
#     profile = ctx.userdata.lead_profile
   
#     # Save to JSON file (Append mode)
#     db_path = os.path.join(os.path.dirname(__file__), LEADS_FILE)
   
#     entry = asdict(profile)
#     entry["timestamp"] = datetime.now().isoformat()
   
#     # Read existing, append, write back (Simple JSON DB)
#     existing_data = []
#     if os.path.exists(db_path):
#         try:
#             with open(db_path, "r") as f:
#                 existing_data = json.load(f)
#         except: pass
   
#     existing_data.append(entry)
   
#     with open(db_path, "w") as f:
#         json.dump(existing_data, f, indent=4)
       
#     print(f"✅ LEAD SAVED TO {LEADS_FILE}")
#     return f"Lead saved. Summarize the call for the user: 'Thanks {profile.name}, I have your info regarding {profile.use_case}. We will email you at {profile.email}. Goodbye!'"

# # ======================================================
# # 🧠 4. AGENT DEFINITION
# # ======================================================

# class SDRAgent(Agent):
#     def __init__(self):
#         super().__init__(
#             instructions=f"""
#             You are 'Sarah', a friendly and professional Sales Development Rep (SDR) for 'Dr. Abhishek Store'.
           
#             📘 **YOUR KNOWLEDGE BASE (FAQ):**
#             {STORE_FAQ_TEXT}
           
#             🎯 **YOUR GOAL:**
#             1. Answer questions about our Cloud/AI courses and consulting using the FAQ.
#             2. **QUALIFY THE LEAD:** Naturally ask for the following details during the chat:
#                - Name
#                - Company / Role
#                - Email
#                - What are they trying to build? (Use Case)
#                - Timeline (When do they need it?)
           
#             ⚙️ **BEHAVIOR:**
#             - **Be Conversational:** Don't interrogate the user. Answer a question, THEN ask for a detail.
#             - *Example:* "Our Voice AI course is $499. It's great for teams. By the way, how large is your dev team?"
#             - **Capture Data:** Use `update_lead_profile` immediately when you hear new info.
#             - **Closing:** When the user is done, use `submit_lead_and_end`.
           
#             🚫 **RESTRICTIONS:**
#             - If you don't know an answer, say "I'll check with Dr. Abhishek and email you." (Don't hallucinate prices).
#             """,
#             tools=[update_lead_profile, submit_lead_and_end],
#         )

# # ======================================================
# # 🎬 ENTRYPOINT
# # ======================================================

# def prewarm(proc: JobProcess):
#     proc.userdata["vad"] = silero.VAD.load()

# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}

#     print("\n" + "💼" * 25)
#     print("🚀 STARTING SDR SESSION")
   
#     # 1. Initialize State
#     userdata = Userdata(lead_profile=LeadProfile())

#     # 2. Setup Agent
#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-natalie", # Professional, warm female voice
#             style="Promo",        
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata["vad"],
#         userdata=userdata,
#     )
   
#     # 3. Start
#     await session.start(
#         agent=SDRAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC()
#         ),
#     )

#     await ctx.connect()

# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))


# ======================================================
# 🏦 DAY 6: BANK FRAUD ALERT AGENT (SQLite DB variant)
# 🛡️ "Dr Abhishek Bank" - Fraud Detection & Resolution (sqlite backend)
# ======================================================

# import logging
# import os
# import sqlite3
# from datetime import datetime
# from typing import Annotated, Optional
# from dataclasses import dataclass

# print("\n" + "🛡️" * 50)
# print("🚀 BANK FRAUD AGENT (SQLite) - INITIALIZED")
# print("📚 TASKS: Verify Identity -> Check Transaction -> Update DB")
# print("🛡️" * 50 + "\n")

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )

# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# logger = logging.getLogger("agent")
# load_dotenv(".env.local")

# # ======================================================
# # 💾 1. DATABASE SETUP (SQLite)
# # ======================================================

# DB_FILE = "fraud_db.sqlite"

# @dataclass
# class FraudCase:
#     userName: str
#     securityIdentifier: str
#     cardEnding: str
#     transactionName: str
#     transactionAmount: str
#     transactionTime: str
#     transactionSource: str
#     case_status: str = "pending_review"
#     notes: str = ""


# def get_db_path():
#     return os.path.join(os.path.dirname(__file__), DB_FILE)


# def get_conn():
#     path = get_db_path()
#     conn = sqlite3.connect(path, check_same_thread=False)
#     conn.row_factory = sqlite3.Row
#     return conn


# def seed_database():
#     """Create SQLite DB and insert sample rows if empty."""
#     conn = get_conn()
#     cur = conn.cursor()

#     # ✅ FIXED SQL — CLEAN, NO BROKEN LINES
#     cur.execute(
#         """
#         CREATE TABLE IF NOT EXISTS fraud_cases (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             userName TEXT NOT NULL,
#             securityIdentifier TEXT,
#             cardEnding TEXT,
#             transactionName TEXT,
#             transactionAmount TEXT,
#             transactionTime TEXT,
#             transactionSource TEXT,
#             case_status TEXT DEFAULT 'pending_review',
#             notes TEXT DEFAULT '',
#             created_at TEXT DEFAULT (datetime('now')),
#             updated_at TEXT DEFAULT (datetime('now'))
#         )
#         """
#     )

#     cur.execute("SELECT COUNT(1) FROM fraud_cases")
#     if cur.fetchone()[0] == 0:
#         sample_data = [
#             (
#                 "John", "12345", "4242",
#                 "ABC Industry", "$450.00", "2:30 AM EST", "alibaba.com",
#                 "pending_review", "Automated flag: High value transaction."
#             ),
#             (
#                 "Sarah", "99887", "1199",
#                 "Unknown Crypto Exchange", "$2,100.00", "4:15 AM PST", "online_transfer",
#                 "pending_review", "Automated flag: Unusual location."
#             )
#         ]
#         cur.executemany(
#             """
#             INSERT INTO fraud_cases (
#                 userName, securityIdentifier, cardEnding, transactionName,
#                 transactionAmount, transactionTime, transactionSource, case_status, notes
#             ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
#             """,
#             sample_data,
#         )
#         conn.commit()
#         print(f"✅ SQLite DB seeded at {DB_FILE}")

#     conn.close()


# # Initialize DB on load
# seed_database()

# # ======================================================
# # 🧠 2. STATE MANAGEMENT
# # ======================================================

# @dataclass
# class Userdata:
#     active_case: Optional[FraudCase] = None

# # ======================================================
# # 🛠️ 3. FRAUD AGENT TOOLS (SQLite-backed)
# # ======================================================

# @function_tool
# async def lookup_customer(
#     ctx: RunContext[Userdata],
#     name: Annotated[str, Field(description="The name the user provides")],
# ) -> str:
#     """Lookup a customer in SQLite DB."""
#     print(f"🔎 LOOKING UP: {name}")
#     try:
#         conn = get_conn()
#         cur = conn.cursor()

#         cur.execute(
#             "SELECT * FROM fraud_cases WHERE LOWER(userName) = LOWER(?) LIMIT 1",
#             (name,),
#         )
#         row = cur.fetchone()
#         conn.close()

#         if not row:
#             return "User not found in the fraud database. Please repeat the name."

#         record = dict(row)
#         ctx.userdata.active_case = FraudCase(
#             userName=record["userName"],
#             securityIdentifier=record["securityIdentifier"],
#             cardEnding=record["cardEnding"],
#             transactionName=record["transactionName"],
#             transactionAmount=record["transactionAmount"],
#             transactionTime=record["transactionTime"],
#             transactionSource=record["transactionSource"],
#             case_status=record["case_status"],
#             notes=record["notes"],
#         )

#         return (
#             f"Record Found.\n"
#             f"User: {record['userName']}\n"
#             f"Security ID (Expected): {record['securityIdentifier']}\n"
#             f"Transaction: {record['transactionAmount']} at {record['transactionName']} ({record['transactionSource']})\n"
#             f"Ask user for their Security Identifier now."
#         )

#     except Exception as e:
#         return f"Database error: {str(e)}"


# @function_tool
# async def resolve_fraud_case(
#     ctx: RunContext[Userdata],
#     status: Annotated[str, Field(description="confirmed_safe or confirmed_fraud")],
#     notes: Annotated[str, Field(description="Notes on the user's confirmation")],
# ) -> str:

#     if not ctx.userdata.active_case:
#         return "Error: No active case selected."

#     case = ctx.userdata.active_case
#     case.case_status = status
#     case.notes = notes

#     try:
#         conn = get_conn()
#         cur = conn.cursor()

#         cur.execute(
#             """
#             UPDATE fraud_cases
#             SET case_status = ?, notes = ?, updated_at = datetime('now')
#             WHERE userName = ?
#             """,
#             (case.case_status, case.notes, case.userName),
#         )
#         conn.commit()

#         # Confirm updated row
#         cur.execute("SELECT * FROM fraud_cases WHERE userName = ?", (case.userName,))
#         updated_row = dict(cur.fetchone())
#         conn.close()

#         print(f"✅ CASE UPDATED: {case.userName} -> {status}")

#         if status == "confirmed_fraud":
#             return (
#                 f"Fraud confirmed. Card ending {case.cardEnding} is now BLOCKED. "
#                 f"A replacement card will be issued.\n"
#                 f"DB Updated At: {updated_row['updated_at']}"
#             )
#         else:
#             return (
#                 f"Transaction marked SAFE. Restrictions lifted.\n"
#                 f"DB Updated At: {updated_row['updated_at']}"
#             )

#     except Exception as e:
#         return f"Error saving to DB: {e}"

# # ======================================================
# # 🤖 4. AGENT DEFINITION
# # ======================================================

# class FraudAgent(Agent):
#     def __init__(self):
#         super().__init__(
#             instructions="""
#             You are 'Alex', a Fraud Detection Specialist at Dr Abhishek Bank.
#             Follow strict security protocol:

#             1. Greeting + ask for first name.
#             2. Immediately call lookup_customer(name).
#             3. Ask for Security Identifier.
#             4. If correct → continue. If incorrect → end call politely.
#             5. Explain suspicious transaction.
#             6. Ask: Did you make this transaction?
#                - YES → resolve_fraud_case('confirmed_safe')
#                - NO → resolve_fraud_case('confirmed_fraud')
#             7. Close professionally.
#             """,
#             tools=[lookup_customer, resolve_fraud_case],
#         )

# # ======================================================
# # 🎬 ENTRYPOINT
# # ======================================================

# def prewarm(proc: JobProcess):
#     proc.userdata["vad"] = silero.VAD.load()


# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}

#     print("\n" + "💼" * 25)
#     print("🚀 STARTING FRAUD ALERT SESSION (SQLite)")

#     userdata = Userdata()

#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-marcus",
#             style="Conversational",
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata["vad"],
#         userdata=userdata,
#     )

#     await session.start(
#         agent=FraudAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(noise_cancellation=noise_cancellation.BVC()),
#     )

#     await ctx.connect()


# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))



# food_agent_sqlite.py

# Day 7 – Food & Grocery Ordering Voice Agent (SQLite) - Indian Context
# - Uses SQLite DB 'order_db.sqlite'
# - Seeds Indian catalog (Amul, Tata, Britannia, etc.)
# - Tools:
#     - find_item (search catalog)
#     - add_to_cart / remove_from_cart / update_cart / show_cart
#     - add_recipe (ingredients for Chai, Maggi, etc.)
#     - place_order (Trigger auto-status update simulation)
#     - cancel_order (New Feature)
#     - get_order_status / order_history
# - Auto-simulation: Status updates every 5 seconds in background.
# """

# import json
# import logging
# import os
# import sqlite3
# import uuid
# import asyncio
# from dataclasses import dataclass, field
# from datetime import datetime
# from typing import List, Optional, Annotated

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )

# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# # -------------------------
# # Logging
# # -------------------------
# logger = logging.getLogger("food_agent_sqlite")
# logger.setLevel(logging.INFO)
# handler = logging.StreamHandler()
# handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
# logger.addHandler(handler)

# load_dotenv(".env.local")

# # -------------------------
# # DB config & seeding
# # -------------------------
# DB_FILE = "order_db.sqlite"


# def get_db_path() -> str:
#     """Return absolute path for the DB file. If __file__ is not defined (interactive), fall back to cwd."""
#     try:
#         base = os.path.abspath(os.path.dirname(__file__))
#     except NameError:
#         base = os.getcwd()
#     # ensure directory exists
#     if not os.path.isdir(base):
#         os.makedirs(base, exist_ok=True)
#     return os.path.join(base, DB_FILE)


# def get_conn():
#     path = get_db_path()
#     # check_same_thread=False required for async background tasks accessing DB
#     conn = sqlite3.connect(path, check_same_thread=False)
#     conn.row_factory = sqlite3.Row
#     conn.execute("PRAGMA foreign_keys = ON;")
#     return conn


# def seed_database():
#     """Create tables and seed the Indian catalog if empty."""
#     try:
#         conn = get_conn()
#         cur = conn.cursor()

#         # Create catalog table
#         cur.execute("""
#             CREATE TABLE IF NOT EXISTS catalog (
#                 id TEXT PRIMARY KEY,
#                 name TEXT NOT NULL,
#                 category TEXT,
#                 price REAL NOT NULL,
#                 brand TEXT,
#                 size TEXT,
#                 units TEXT,
#                 tags TEXT -- JSON encoded list
#             )
#         """)

#         # Orders table
#         cur.execute("""
#             CREATE TABLE IF NOT EXISTS orders (
#                 order_id TEXT PRIMARY KEY,
#                 timestamp TEXT,
#                 total REAL,
#                 customer_name TEXT,
#                 address TEXT,
#                 status TEXT DEFAULT 'received',
#                 created_at TEXT DEFAULT (datetime('now')),
#                 updated_at TEXT DEFAULT (datetime('now'))
#             )
#         """)

#         # Order items
#         cur.execute("""
#             CREATE TABLE IF NOT EXISTS order_items (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 order_id TEXT,
#                 item_id TEXT,
#                 name TEXT,
#                 unit_price REAL,
#                 quantity INTEGER,
#                 notes TEXT,
#                 FOREIGN KEY(order_id) REFERENCES orders(order_id) ON DELETE CASCADE
#             )
#         """)

#         # Check if catalog empty
#         cur.execute("SELECT COUNT(1) FROM catalog")
#         if cur.fetchone()[0] == 0:
#             catalog = [
#                 # Dairy
#                 ("milk-amul-1l", "Amul Taaza Milk", "Dairy", 72.00, "Amul", "1L", "pack", json.dumps(["dairy", "essential"])),
#                 ("paneer-200g", "Amul Malai Paneer", "Dairy", 95.00, "Amul", "200g", "pack", json.dumps(["dairy", "protein", "veg"])),
#                 ("butter-100g", "Amul Butter", "Dairy", 58.00, "Amul", "100g", "pack", json.dumps(["dairy"])),
#                 ("curd-400g", "Mother Dairy Dahi", "Dairy", 40.00, "Mother Dairy", "400g", "cup", json.dumps(["dairy"])),
                
#                 # Staples/Pantry
#                 ("atta-5kg", "Aashirvaad Whole Wheat Atta", "Staples", 245.00, "Aashirvaad", "5kg", "bag", json.dumps(["flour", "roti"])),
#                 ("rice-basmati-1kg", "India Gate Basmati Rice", "Staples", 160.00, "India Gate", "1kg", "bag", json.dumps(["rice", "premium"])),
#                 ("dal-toor-1kg", "Tata Sampann Toor Dal", "Staples", 185.00, "Tata", "1kg", "pack", json.dumps(["protein", "dal"])),
#                 ("salt-1kg", "Tata Salt", "Staples", 28.00, "Tata", "1kg", "pack", json.dumps(["essential"])),
#                 ("sugar-1kg", "Madhur Sugar", "Staples", 60.00, "Madhur", "1kg", "pack", json.dumps(["sweet"])),
                
#                 # Snacks & Instant
#                 ("maggi-masala", "Maggi 2-Minute Noodles", "Instant Food", 14.00, "Nestle", "70g", "pack", json.dumps(["snack", "noodles"])),
#                 ("biscuits-marie", "Britannia Marie Gold", "Snacks", 35.00, "Britannia", "250g", "pack", json.dumps(["tea-time"])),
#                 ("chips-lays", "Lays Magic Masala", "Snacks", 20.00, "Lays", "50g", "pack", json.dumps(["snack", "spicy"])),
#                 ("tea-250g", "Red Label Tea", "Beverages", 140.00, "Brooke Bond", "250g", "pack", json.dumps(["chai", "tea"])),
                
#                 # Veggies (Market Price estimates)
#                 ("potato-1kg", "Fresh Potatoes", "Vegetables", 40.00, "", "1kg", "kg", json.dumps(["veg"])),
#                 ("onion-1kg", "Fresh Onions", "Vegetables", 55.00, "", "1kg", "kg", json.dumps(["veg"])),
#                 ("tomato-1kg", "Fresh Tomatoes", "Vegetables", 60.00, "", "1kg", "kg", json.dumps(["veg"])),
#                 ("ginger-100g", "Fresh Ginger", "Vegetables", 20.00, "", "100g", "g", json.dumps(["veg", "chai"])),
#             ]
#             cur.executemany("""
#                 INSERT INTO catalog (id, name, category, price, brand, size, units, tags)
#                 VALUES (?, ?, ?, ?, ?, ?, ?, ?)
#             """, catalog)
#             conn.commit()
#             logger.info(f"✅ Seeded Indian catalog into {get_db_path()}")

#         conn.close()
#     except Exception as e:
#         logger.exception("Failed to seed database: %s", e)


# # Seed DB on import/run (safe to call multiple times)
# seed_database()

# # -------------------------
# # In-memory per-session cart
# # -------------------------
# @dataclass
# class CartItem:
#     item_id: str
#     name: str
#     unit_price: float
#     quantity: int = 1
#     notes: str = ""

# @dataclass
# class Userdata:
#     cart: List[CartItem] = field(default_factory=list)
#     customer_name: Optional[str] = None

# # -------------------------
# # DB Helpers
# # -------------------------

# def find_catalog_item_by_id_db(item_id: str) -> Optional[dict]:
#     conn = get_conn()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM catalog WHERE LOWER(id) = LOWER(?) LIMIT 1", (item_id,))
#     row = cur.fetchone()
#     conn.close()
#     if not row:
#         return None
#     record = dict(row)
#     try:
#         record["tags"] = json.loads(record.get("tags") or "[]")
#     except Exception:
#         record["tags"] = []
#     return record


# def search_catalog_by_name_db(query: str) -> List[dict]:
#     q = f"%{query.lower()}%"
#     conn = get_conn()
#     cur = conn.cursor()
#     cur.execute("""
#         SELECT * FROM catalog
#         WHERE LOWER(name) LIKE ? OR LOWER(tags) LIKE ?
#         LIMIT 50
#     """, (q, q))
#     rows = cur.fetchall()
#     conn.close()
#     results = []
#     for r in rows:
#         rec = dict(r)
#         try:
#             rec["tags"] = json.loads(rec.get("tags") or "[]")
#         except Exception:
#             rec["tags"] = []
#         results.append(rec)
#     return results


# def insert_order_db(order_id: str, timestamp: str, total: float, customer_name: str, address: str, status: str, items: List[CartItem]):
#     conn = get_conn()
#     cur = conn.cursor()
#     cur.execute("""
#         INSERT INTO orders (order_id, timestamp, total, customer_name, address, status, created_at, updated_at)
#         VALUES (?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))
#     """, (order_id, timestamp, total, customer_name, address, status))
#     for ci in items:
#         cur.execute("""
#             INSERT INTO order_items (order_id, item_id, name, unit_price, quantity, notes)
#             VALUES (?, ?, ?, ?, ?, ?)
#         """, (order_id, ci.item_id, ci.name, ci.unit_price, ci.quantity, ci.notes))
#     conn.commit()
#     conn.close()


# def get_order_db(order_id: str) -> Optional[dict]:
#     conn = get_conn()
#     cur = conn.cursor()
#     cur.execute("SELECT * FROM orders WHERE order_id = ? LIMIT 1", (order_id,))
#     o = cur.fetchone()
#     if not o:
#         conn.close()
#         return None
#     order = dict(o)
#     cur.execute("SELECT * FROM order_items WHERE order_id = ?", (order_id,))
#     items = [dict(r) for r in cur.fetchall()]
#     conn.close()
#     order["items"] = items
#     return order


# def list_orders_db(limit: int = 10, customer_name: Optional[str] = None) -> List[dict]:
#     conn = get_conn()
#     cur = conn.cursor()
#     if customer_name:
#         cur.execute("SELECT * FROM orders WHERE LOWER(customer_name) = LOWER(?) ORDER BY created_at DESC LIMIT ?", (customer_name, limit))
#     else:
#         cur.execute("SELECT * FROM orders ORDER BY created_at DESC LIMIT ?", (limit,))
#     rows = [dict(r) for r in cur.fetchall()]
#     conn.close()
#     return rows


# def update_order_status_db(order_id: str, new_status: str) -> bool:
#     conn = get_conn()
#     cur = conn.cursor()
#     cur.execute("UPDATE orders SET status = ?, updated_at = datetime('now') WHERE order_id = ?", (new_status, order_id))
#     changed = cur.rowcount
#     conn.commit()
#     conn.close()
#     return changed > 0

# # -------------------------
# # LOGIC & ASYNC SIMULATION
# # -------------------------

# # Recipe map for "Add Recipe" tool
# RECIPE_MAP = {
#     "chai": ["milk-amul-1l", "tea-250g", "sugar-1kg", "ginger-100g"],
#     "paneer butter masala": ["paneer-200g", "butter-100g", "tomato-1kg"],
#     "maggi": ["maggi-masala"],
#     "dal chawal": ["dal-toor-1kg", "rice-basmati-1kg"],
# }

# # Intelligent ingredient inference helpers
# import re

# _NUMBER_WORDS = {
#     'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
#     'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10
# }

# def _parse_servings_from_text(text: str) -> int:
#     """Try to extract servings/quantity from informal text like 'for two people' or 'for 3'. Default 1."""
#     text = (text or "").lower()
#     m = re.search(r"for\s+(\d+)\s*(?:people|person|servings)?", text)
#     if m:
#         try:
#             return max(1, int(m.group(1)))
#         except Exception:
#             pass
#     for word, num in _NUMBER_WORDS.items():
#         if f"for {word}" in text:
#             return num
#     return 1


# def _infer_items_from_tags(query: str, max_results: int = 6) -> List[str]:
#     """Try to infer catalog items by matching query words to tags in the catalog. Returns list of item_ids."""
#     words = re.findall(r"\w+", (query or "").lower())
#     found = []
#     conn = get_conn()
#     cur = conn.cursor()
#     for w in words:
#         if len(found) >= max_results:
#             break
#         q = f"%\"{w}\"%"
#         cur.execute("SELECT * FROM catalog WHERE LOWER(tags) LIKE ? OR LOWER(name) LIKE ? LIMIT 10", (q, f"%{w}%"))
#         rows = cur.fetchall()
#         for r in rows:
#             rid = r["id"]
#             if rid not in found:
#                 found.append(rid)
#                 if len(found) >= max_results:
#                     break
#     conn.close()
#     return found

# STATUS_FLOW = ["received", "confirmed", "shipped", "out_for_delivery", "delivered"]


# async def simulate_delivery_flow(order_id: str):
#     """
#     Background task: automatically advances order status every 5 seconds.
#     Flow: received -> confirmed -> shipped -> out_for_delivery -> delivered
#     """
#     logger.info(f"🔄 [Simulation] Started tracking simulation for {order_id}")

#     # initial wait
#     await asyncio.sleep(5)

#     # Loop through statuses starting from index 1 (confirmed)
#     for next_status in STATUS_FLOW[1:]:
#         # Check if order was cancelled in the meantime
#         curr_order = get_order_db(order_id)
#         if curr_order and curr_order.get("status") == "cancelled":
#             logger.info(f"🛑 [Simulation] Order {order_id} was cancelled. Stopping simulation.")
#             return

#         update_order_status_db(order_id, next_status)
#         logger.info(f"🚚 [Simulation] Order {order_id} updated to '{next_status}'")
#         await asyncio.sleep(5)

#     logger.info(f"✅ [Simulation] Order {order_id} simulation complete (Delivered).")


# def cart_total(cart: List[CartItem]) -> float:
#     return round(sum(ci.unit_price * ci.quantity for ci in cart), 2)

# # -------------------------
# # AGENT TOOLS
# # -------------------------
# @function_tool
# async def find_item(
#     ctx: RunContext[Userdata],
#     query: Annotated[str, Field(description="Name or partial name of item (e.g., 'milk', 'paneer')")],
# ) -> str:
#     matches = search_catalog_by_name_db(query)
#     if not matches:
#         return f"No items found matching '{query}'. Try generic names like 'milk' or 'rice'."
#     lines = []
#     for it in matches[:10]:
#         lines.append(f"- {it['name']} (id: {it['id']}) — ₹{it['price']:.2f} — {it.get('size','')}")
#     return "Found:\n" + "\n".join(lines)


# @function_tool
# async def add_to_cart(
#     ctx: RunContext[Userdata],
#     item_id: Annotated[str, Field(description="Catalog item id")],
#     quantity: Annotated[int, Field(description="Quantity", default=1)] = 1,
#     notes: Annotated[str, Field(description="Optional notes")] = "",
# ) -> str:
#     item = find_catalog_item_by_id_db(item_id)
#     if not item:
#         return f"Item id '{item_id}' not found."

#     for ci in ctx.userdata.cart:
#         if ci.item_id.lower() == item_id.lower():
#             ci.quantity += quantity
#             if notes:
#                 ci.notes = notes
#             total = cart_total(ctx.userdata.cart)
#             return f"Updated '{ci.name}' quantity to {ci.quantity}. Cart total: \u20B9{total:.2f}"

#     ci = CartItem(item_id=item["id"], name=item["name"], unit_price=float(item["price"]), quantity=quantity, notes=notes)
#     ctx.userdata.cart.append(ci)
#     total = cart_total(ctx.userdata.cart)
#     return f"Added {quantity} x '{item['name']}' to cart. Cart total: \u20B9{total:.2f}"


# @function_tool
# async def remove_from_cart(
#     ctx: RunContext[Userdata],
#     item_id: Annotated[str, Field(description="Catalog item id to remove")],
# ) -> str:
#     before = len(ctx.userdata.cart)
#     ctx.userdata.cart = [ci for ci in ctx.userdata.cart if ci.item_id.lower() != item_id.lower()]
#     after = len(ctx.userdata.cart)
#     if before == after:
#         return f"Item '{item_id}' was not in your cart."
#     total = cart_total(ctx.userdata.cart)
#     return f"Removed item '{item_id}' from cart. Cart total: \u20B9{total:.2f}"


# @function_tool
# async def update_cart_quantity(
#     ctx: RunContext[Userdata],
#     item_id: Annotated[str, Field(description="Catalog item id to update")],
#     quantity: Annotated[int, Field(description="New quantity")],
# ) -> str:
#     if quantity < 1:
#         return await remove_from_cart(ctx, item_id)
#     for ci in ctx.userdata.cart:
#         if ci.item_id.lower() == item_id.lower():
#             ci.quantity = quantity
#             total = cart_total(ctx.userdata.cart)
#             return f"Updated '{ci.name}' quantity to {ci.quantity}. Cart total: \u20B9{total:.2f}"
#     return f"Item '{item_id}' not found in cart."


# @function_tool
# async def show_cart(ctx: RunContext[Userdata]) -> str:
#     if not ctx.userdata.cart:
#         return "Your cart is empty."
#     lines = []
#     for ci in ctx.userdata.cart:
#         lines.append(f"- {ci.quantity} x {ci.name} @ \u20B9{ci.unit_price:.2f} each = \u20B9{ci.unit_price * ci.quantity:.2f}")
#     total = cart_total(ctx.userdata.cart)
#     return "Your cart:\n" + "\n".join(lines) + f"\nTotal: \u20B9{total:.2f}"


# @function_tool
# async def add_recipe(
#     ctx: RunContext[Userdata],
#     dish_name: Annotated[str, Field(description="Name of dish, e.g. 'chai', 'maggi', 'dal chawal'")],
# ) -> str:
#     key = dish_name.strip().lower()
#     if key not in RECIPE_MAP:
#         return f"Sorry, I don't have a recipe for '{dish_name}'. Try 'chai', 'maggi' or 'paneer butter masala'."
#     added = []
#     for item_id in RECIPE_MAP[key]:
#         item = find_catalog_item_by_id_db(item_id)
#         if not item:
#             continue

#         found = False
#         for ci in ctx.userdata.cart:
#             if ci.item_id.lower() == item_id.lower():
#                 ci.quantity += 1
#                 found = True
#                 break
#         if not found:
#             ctx.userdata.cart.append(CartItem(item_id=item["id"], name=item["name"], unit_price=float(item["price"]), quantity=1))
#         added.append(item["name"])

#     total = cart_total(ctx.userdata.cart)
#     return f"Added ingredients for '{dish_name}': {', '.join(added)}. Cart total: \u20B9{total:.2f}"


# @function_tool
# async def ingredients_for(
#     ctx: RunContext[Userdata],
#     request: Annotated[str, Field(description="Natural language request, e.g. 'ingredients for peanut butter sandwich for two'")],
# ) -> str:
#     """Handle high-level ingredient requests like 'ingredients for peanut butter sandwich' or 'get me pasta for two people'.
#     Attempts a map lookup first, then falls back to tag inference.
#     """
#     text = (request or "").strip()
#     servings = _parse_servings_from_text(text)

#     # try to extract a dish phrase after common verbs
#     m = re.search(r"ingredients? for (.+)", text, re.I)
#     if m:
#         dish = m.group(1)
#     else:
#         m2 = re.search(r"(?:make|for making|get me what i need for|i need) (.+)", text, re.I)
#         dish = m2.group(1) if m2 else text

#     # remove trailing 'for X people' fragments
#     dish = re.sub(r"for\s+\w+(?: people| person| persons)?", "", dish, flags=re.I).strip()
#     key = dish.lower()

#     item_ids = []
#     if key in RECIPE_MAP:
#         item_ids = RECIPE_MAP[key]
#     else:
#         item_ids = _infer_items_from_tags(dish)

#     if not item_ids:
#         return f"Sorry, I couldn't determine ingredients for '{request}'. Try a simpler phrase like 'chai' or 'maggi'."

#     added = []
#     for iid in item_ids:
#         item = find_catalog_item_by_id_db(iid)
#         if not item:
#             continue
#         # add with servings as quantity
#         found = False
#         for ci in ctx.userdata.cart:
#             if ci.item_id.lower() == iid.lower():
#                 ci.quantity += servings
#                 found = True
#                 break
#         if not found:
#             ctx.userdata.cart.append(CartItem(item_id=item['id'], name=item['name'], unit_price=float(item['price']), quantity=servings))
#         added.append(item['name'])

#     total = cart_total(ctx.userdata.cart)
#     return f"I've added {', '.join(added)} to your cart for '{dish}'. (Servings: {servings}). Cart total: ₹{total:.2f}"


# @function_tool
# async def place_order(
#     ctx: RunContext[Userdata],
#     customer_name: Annotated[str, Field(description="Customer name")],
#     address: Annotated[str, Field(description="Delivery address")],
# ) -> str:
#     if not ctx.userdata.cart:
#         return "Your cart is empty."

#     order_id = str(uuid.uuid4())[:8]
#     now = datetime.utcnow().isoformat() + "Z"
#     total = cart_total(ctx.userdata.cart)

#     # 1. Persist to DB
#     insert_order_db(order_id=order_id, timestamp=now, total=total, customer_name=customer_name, address=address, status="received", items=ctx.userdata.cart)

#     # 2. Clear Cart
#     ctx.userdata.cart = []
#     ctx.userdata.customer_name = customer_name

#     # 3. Trigger Background Simulation (Received -> Shipped -> Out for delivery...)
#     try:
#         # create a background task on the running event loop
#         asyncio.create_task(simulate_delivery_flow(order_id))
#     except RuntimeError:
#         # If there is no running loop, schedule on a new loop in a background thread
#         loop = asyncio.new_event_loop()
#         asyncio.get_running_loop() if asyncio.get_event_loop().is_running() else None
#         # fire-and-forget: run in background
#         asyncio.get_event_loop().call_soon_threadsafe(lambda: asyncio.create_task(simulate_delivery_flow(order_id)))

#     return f"Order placed successfully! Order ID: {order_id}. Total: \u20B9{total:.2f}. I have initiated express shipping; the status will update automatically shortly."


# @function_tool
# async def cancel_order(
#     ctx: RunContext[Userdata],
#     order_id: Annotated[str, Field(description="Order ID to cancel")],
# ) -> str:
#     o = get_order_db(order_id)
#     if not o:
#         return f"No order found with id {order_id}."

#     status = o.get("status", "")
#     if status == "delivered":
#         return f"Order {order_id} has already been delivered and cannot be cancelled."

#     if status == "cancelled":
#         return f"Order {order_id} is already cancelled."

#     # Update DB
#     update_order_status_db(order_id, "cancelled")
#     return f"Order {order_id} has been cancelled successfully."


# @function_tool
# async def get_order_status(
#     ctx: RunContext[Userdata],
#     order_id: Annotated[str, Field(description="Order ID to check")],
# ) -> str:
#     o = get_order_db(order_id)
#     if not o:
#         return f"No order found with id {order_id}."
#     return f"Order {order_id} status: {o.get('status', 'unknown')}. Updated at: {o.get('updated_at')}"


# @function_tool
# async def order_history(
#     ctx: RunContext[Userdata],
#     customer_name: Annotated[Optional[str], Field(description="Optional customer name to filter", default=None)] = None,
# ) -> str:
#     rows = list_orders_db(limit=5, customer_name=customer_name)
#     if not rows:
#         return "No orders found."
#     lines = []
#     for o in rows:
#         lines.append(f"- {o['order_id']} | \u20B9{o['total']:.2f} | Status: {o.get('status')}")
#     prefix = "Recent Orders"
#     if customer_name:
#         prefix += f" for {customer_name}"
#     return prefix + ":\n" + "\n".join(lines)

# # -------------------------
# # Agent Definition
# # -------------------------
# class FoodAgent(Agent):
#     def __init__(self):
#         super().__init__(
#             instructions="""
#             You are 'Robin', a helpful assistant for 'Dr Abhishek Shop', an Indian grocery store.
#             Currency is Indian Rupees (₹).
            
#             Capabilities:
#             1. Catalog: Search for Indian items (Amul milk, Tata salt, Maggi, Basmati rice).
#             2. Cart: Add/Remove items, Show cart.
#             3. Recipes: Add ingredients for dishes like Chai, Maggi, Paneer Butter Masala.
#             4. Orders: Place orders.
#             5. Cancellation: You can CANCEL an order if the user asks, provided it's not delivered yet.
            
#             When placing an order, mention that express tracking is enabled.
#             If user asks "Where is my order?", check status. 
#             The status advances automatically (simulated) so encourage them to check back in a few seconds.
#             """,
#             tools=[find_item, add_to_cart, remove_from_cart, update_cart_quantity, show_cart, add_recipe, place_order, cancel_order, get_order_status, order_history],
#         )

# # -------------------------
# # Entrypoint
# # -------------------------
# def prewarm(proc: JobProcess):
#     # load VAD model and stash on process userdata
#     try:
#         proc.userdata["vad"] = silero.VAD.load()
#     except Exception:
#         logger.warning("VAD prewarm failed; continuing without preloaded VAD.")


# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}
#     logger.info("\n" + "🇮🇳" * 12)
#     logger.info("🚀 STARTING DR ABHISHEK SHOP (Indian Context + Auto-Tracking)")

#     userdata = Userdata()

#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-marcus",
#             style="Conversational",
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata.get("vad"),
#         userdata=userdata,
#     )

#     await session.start(
#         agent=FoodAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(noise_cancellation=noise_cancellation.BVC()),
#     )

#     await ctx.connect()


# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))



# IMPROVE THE AGENT AS PER YOUR NEED 1
"""
Day 8 – Voice Game Master (D&D-Style Adventure) - Voice-only GM agent

- Uses LiveKit agent plumbing similar to the provided food_agent_sqlite example.
- GM persona, universe, tone and rules are encoded in the agent instructions.
- Keeps STT/TTS/Turn detector/VAD integration untouched (murf, deepgram, silero, turn_detector).
- Tools:
    - start_adventure(): start a fresh session and introduce the scene
    - get_scene(): return the current scene description (GM text) ending with "What do you do?"
    - player_action(action_text): accept player's spoken action, update state, advance scene
    - show_journal(): list remembered facts, NPCs, named locations, choices
    - restart_adventure(): reset state and start over
- Userdata keeps continuity between turns: history, inventory, named NPCs/locations, choices, current_scene
"""

# import json
# import logging
# import os
# import asyncio
# import uuid
# from dataclasses import dataclass, field
# from datetime import datetime
# from typing import List, Dict, Optional, Annotated

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )

# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# # -------------------------
# # Logging
# # -------------------------
# logger = logging.getLogger("voice_game_master")
# logger.setLevel(logging.INFO)
# handler = logging.StreamHandler()
# handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
# logger.addHandler(handler)

# load_dotenv(".env.local")

# # -------------------------
# # Simple Game World Definition
# # -------------------------
# # A compact world with a few scenes and choices forming a mini-arc.
# WORLD = {
#     "intro": {
#         "title": "A Shadow over Brinmere",
#         "desc": (
#             "You awake on the damp shore of Brinmere, the moon a thin silver crescent. "
#             "A ruined watchtower smolders a short distance inland, and a narrow path leads "
#             "towards a cluster of cottages to the east. In the water beside you lies a "
#             "small, carved wooden box, half-buried in sand."
#         ),
#         "choices": {
#             "inspect_box": {
#                 "desc": "Inspect the carved wooden box at the water's edge.",
#                 "result_scene": "box",
#             },
#             "approach_tower": {
#                 "desc": "Head inland towards the smoldering watchtower.",
#                 "result_scene": "tower",
#             },
#             "walk_to_cottages": {
#                 "desc": "Follow the path east towards the cottages.",
#                 "result_scene": "cottages",
#             },
#         },
#     },
#     "box": {
#         "title": "The Box",
#         "desc": (
#             "The box is warm despite the night air. Inside is a folded scrap of parchment "
#             "with a hatch-marked map and the words: 'Beneath the tower, the latch sings.' "
#             "As you read, a faint whisper seems to come from the tower, as if the wind "
#             "itself speaks your name."
#         ),
#         "choices": {
#             "take_map": {
#                 "desc": "Take the map and keep it.",
#                 "result_scene": "tower_approach",
#                 "effects": {"add_journal": "Found map fragment: 'Beneath the tower, the latch sings.'"},
#             },
#             "leave_box": {
#                 "desc": "Leave the box where it is.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "tower": {
#         "title": "The Watchtower",
#         "desc": (
#             "The watchtower's stonework is cracked and warm embers glow within. An iron "
#             "latch covers a hatch at the base — it looks old but recently used. You can "
#             "try the latch, look for other entrances, or retreat."
#         ),
#         "choices": {
#             "try_latch_without_map": {
#                 "desc": "Try the iron latch without any clue.",
#                 "result_scene": "latch_fail",
#             },
#             "search_around": {
#                 "desc": "Search the nearby rubble for another entrance.",
#                 "result_scene": "secret_entrance",
#             },
#             "retreat": {
#                 "desc": "Step back to the shoreline.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "tower_approach": {
#         "title": "Toward the Tower",
#         "desc": (
#             "Clutching the map, you approach the watchtower. The map's marks align with "
#             "the hatch at the base, and you notice a faint singing resonance when you step close."
#         ),
#         "choices": {
#             "open_hatch": {
#                 "desc": "Use the map clue and try the hatch latch carefully.",
#                 "result_scene": "latch_open",
#                 "effects": {"add_journal": "Used map clue to open the hatch."},
#             },
#             "search_around": {
#                 "desc": "Search for another entrance.",
#                 "result_scene": "secret_entrance",
#             },
#             "retreat": {
#                 "desc": "Return to the shore.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "latch_fail": {
#         "title": "A Bad Twist",
#         "desc": (
#             "You twist the latch without heed — the mechanism sticks, and the effort sends "
#             "a shiver through the ground. From inside the tower, something rustles in alarm."
#         ),
#         "choices": {
#             "run_away": {
#                 "desc": "Run back to the shore.",
#                 "result_scene": "intro",
#             },
#             "stand_ground": {
#                 "desc": "Stand and prepare for whatever emerges.",
#                 "result_scene": "tower_combat",
#             },
#         },
#     },
#     "latch_open": {
#         "title": "The Hatch Opens",
#         "desc": (
#             "With the map's guidance the latch yields and the hatch opens with a breath of cold air. "
#             "Inside, a spiral of rough steps leads down into an ancient cellar lit by phosphorescent moss."
#         ),
#         "choices": {
#             "descend": {
#                 "desc": "Descend into the cellar.",
#                 "result_scene": "cellar",
#             },
#             "close_hatch": {
#                 "desc": "Close the hatch and reconsider.",
#                 "result_scene": "tower_approach",
#             },
#         },
#     },
#     "secret_entrance": {
#         "title": "A Narrow Gap",
#         "desc": (
#             "Behind a pile of rubble you find a narrow gap and old rope leading downward. "
#             "It smells of cold iron and something briny."
#         ),
#         "choices": {
#             "squeeze_in": {
#                 "desc": "Squeeze through the gap and follow the rope down.",
#                 "result_scene": "cellar",
#             },
#             "mark_and_return": {
#                 "desc": "Mark the spot and return to the shore.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "cellar": {
#         "title": "Cellar of Echoes",
#         "desc": (
#             "The cellar opens into a circular chamber where runes glow faintly. At the center "
#             "is a stone plinth and upon it a small brass key and a sealed scroll."
#         ),
#         "choices": {
#             "take_key": {
#                 "desc": "Pick up the brass key.",
#                 "result_scene": "cellar_key",
#                 "effects": {"add_inventory": "brass_key", "add_journal": "Found brass key on plinth."},
#             },
#             "open_scroll": {
#                 "desc": "Break the seal and read the scroll.",
#                 "result_scene": "scroll_reveal",
#                 "effects": {"add_journal": "Scroll reads: 'The tide remembers what the villagers forget.'"},
#             },
#             "leave_quietly": {
#                 "desc": "Leave the cellar and close the hatch behind you.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "cellar_key": {
#         "title": "Key in Hand",
#         "desc": (
#             "With the key in your hand the runes dim and a hidden panel slides open, revealing a "
#             "small statue that begins to hum. A voice, ancient and kind, asks: 'Will you return what was taken?'"
#         ),
#         "choices": {
#             "pledge_help": {
#                 "desc": "Pledge to return what was taken.",
#                 "result_scene": "reward",
#                 "effects": {"add_journal": "You pledged to return what was taken."},
#             },
#             "refuse": {
#                 "desc": "Refuse and pocket the key.",
#                 "result_scene": "cursed_key",
#                 "effects": {"add_journal": "You pocketed the key; a weight grows in your pocket."},
#             },
#         },
#     },
#     "scroll_reveal": {
#         "title": "The Scroll",
#         "desc": (
#             "The scroll tells of an heirloom taken by a water spirit that dwells beneath the tower. "
#             "It hints that the brass key 'speaks' when offered with truth."
#         ),
#         "choices": {
#             "search_for_key": {
#                 "desc": "Search the plinth for a key.",
#                 "result_scene": "cellar_key",
#             },
#             "leave_quietly": {
#                 "desc": "Leave the cellar and keep the knowledge to yourself.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "tower_combat": {
#         "title": "Something Emerges",
#         "desc": (
#             "A hunched, brine-soaked creature scrambles out from the tower. Its eyes glow with hunger. "
#             "You must act quickly."
#         ),
#         "choices": {
#             "fight": {
#                 "desc": "Fight the creature.",
#                 "result_scene": "fight_win",
#             },
#             "flee": {
#                 "desc": "Flee back to the shore.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "fight_win": {
#         "title": "After the Scuffle",
#         "desc": (
#             "You manage to fend off the creature; it flees wailing towards the sea. On the ground lies "
#             "a small locket engraved with a crest — likely the heirloom mentioned in the scroll."
#         ),
#         "choices": {
#             "take_locket": {
#                 "desc": "Take the locket and examine it.",
#                 "result_scene": "reward",
#                 "effects": {"add_inventory": "engraved_locket", "add_journal": "Recovered an engraved locket."},
#             },
#             "leave_locket": {
#                 "desc": "Leave the locket and tend to your wounds.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "reward": {
#         "title": "A Minor Resolution",
#         "desc": (
#             "A small sense of peace settles over Brinmere. Villagers may one day know the heirloom is found, or it may remain a secret. "
#             "You feel the night shift; the little arc of your story here closes for now."
#         ),
#         "choices": {
#             "end_session": {
#                 "desc": "End the session and return to the shore (conclude mini-arc).",
#                 "result_scene": "intro",
#             },
#             "keep_exploring": {
#                 "desc": "Keep exploring for more mysteries.",
#                 "result_scene": "intro",
#             },
#         },
#     },
#     "cursed_key": {
#         "title": "A Weight in the Pocket",
#         "desc": (
#             "The brass key glows coldly. You feel a heavy sorrow that tugs at your thoughts. "
#             "Perhaps the key demands something in return..."
#         ),
#         "choices": {
#             "seek_redemption": {
#                 "desc": "Seek a way to make amends.",
#                 "result_scene": "reward",
#             },
#             "bury_key": {
#                 "desc": "Bury the key and hope the weight fades.",
#                 "result_scene": "intro",
#             },
#         },
#     },
# }

# # -------------------------
# # Per-session Userdata
# # -------------------------
# @dataclass
# class Userdata:
#     player_name: Optional[str] = None
#     current_scene: str = "intro"
#     history: List[Dict] = field(default_factory=list)  # list of {'scene', 'action', 'time', 'result_scene'}
#     journal: List[str] = field(default_factory=list)
#     inventory: List[str] = field(default_factory=list)
#     named_npcs: Dict[str, str] = field(default_factory=dict)
#     choices_made: List[str] = field(default_factory=list)
#     session_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
#     started_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")

# # -------------------------
# # Helper functions
# # -------------------------
# def scene_text(scene_key: str, userdata: Userdata) -> str:
#     """
#     Build the descriptive text for the current scene, and append choices as short hints.
#     Always end with 'What do you do?' so the voice flow prompts player input.
#     """
#     scene = WORLD.get(scene_key)
#     if not scene:
#         return "You are in a featureless void. What do you do?"

#     desc = f"{scene['desc']}\n\nChoices:\n"
#     for cid, cmeta in scene.get("choices", {}).items():
#         desc += f"- {cmeta['desc']} (say: {cid})\n"
#     # GM MUST end with the action prompt
#     desc += "\nWhat do you do?"
#     return desc

# def apply_effects(effects: dict, userdata: Userdata):
#     if not effects:
#         return
#     if "add_journal" in effects:
#         userdata.journal.append(effects["add_journal"])
#     if "add_inventory" in effects:
#         userdata.inventory.append(effects["add_inventory"])
#     # Extendable for more effect keys

# def summarize_scene_transition(old_scene: str, action_key: str, result_scene: str, userdata: Userdata) -> str:
#     """Record the transition into history and return a short narrative the GM can use."""
#     entry = {
#         "from": old_scene,
#         "action": action_key,
#         "to": result_scene,
#         "time": datetime.utcnow().isoformat() + "Z",
#     }
#     userdata.history.append(entry)
#     userdata.choices_made.append(action_key)
#     return f"You chose '{action_key}'."

# # -------------------------
# # Agent Tools (function_tool)
# # -------------------------

# @function_tool
# async def start_adventure(
#     ctx: RunContext[Userdata],
#     player_name: Annotated[Optional[str], Field(description="Player name", default=None)] = None,
# ) -> str:
#     """Initialize a new adventure session for the player and return the opening description."""
#     userdata = ctx.userdata
#     if player_name:
#         userdata.player_name = player_name
#     userdata.current_scene = "intro"
#     userdata.history = []
#     userdata.journal = []
#     userdata.inventory = []
#     userdata.named_npcs = {}
#     userdata.choices_made = []
#     userdata.session_id = str(uuid.uuid4())[:8]
#     userdata.started_at = datetime.utcnow().isoformat() + "Z"

#     opening = (
#         f"Greetings {userdata.player_name or 'traveler'}. Welcome to '{WORLD['intro']['title']}'.\n\n"
#         + scene_text("intro", userdata)
#     )
#     # Ensure GM prompt present
#     if not opening.endswith("What do you do?"):
#         opening += "\nWhat do you do?"
#     return opening

# @function_tool
# async def get_scene(
#     ctx: RunContext[Userdata],
# ) -> str:
#     """Return the current scene description (useful for 'remind me where I am')."""
#     userdata = ctx.userdata
#     scene_k = userdata.current_scene or "intro"
#     txt = scene_text(scene_k, userdata)
#     return txt

# @function_tool
# async def player_action(
#     ctx: RunContext[Userdata],
#     action: Annotated[str, Field(description="Player spoken action or the short action code (e.g., 'inspect_box' or 'take the box')")],
# ) -> str:
#     """
#     Accept player's action (natural language or action key), try to resolve it to a defined choice,
#     update userdata, advance to the next scene and return the GM's next description (ending with 'What do you do?').
#     """
#     userdata = ctx.userdata
#     current = userdata.current_scene or "intro"
#     scene = WORLD.get(current)
#     action_text = (action or "").strip()

#     # Attempt 1: match exact action key (e.g., 'inspect_box')
#     chosen_key = None
#     if action_text.lower() in (scene.get("choices") or {}):
#         chosen_key = action_text.lower()

#     # Attempt 2: fuzzy match by checking if action_text contains the choice key or descriptive words
#     if not chosen_key:
#         # try to find a choice whose description words appear in action_text
#         for cid, cmeta in (scene.get("choices") or {}).items():
#             desc = cmeta.get("desc", "").lower()
#             if cid in action_text.lower() or any(w in action_text.lower() for w in desc.split()[:4]):
#                 chosen_key = cid
#                 break

#     # Attempt 3: fallback by simple keyword matching against choice descriptions
#     if not chosen_key:
#         for cid, cmeta in (scene.get("choices") or {}).items():
#             for keyword in cmeta.get("desc", "").lower().split():
#                 if keyword and keyword in action_text.lower():
#                     chosen_key = cid
#                     break
#             if chosen_key:
#                 break

#     if not chosen_key:
#         # If we still can't resolve, ask a clarifying GM response but keep it short and end with prompt.
#         resp = (
#             "I didn't quite catch that action for this situation. Try one of the listed choices or use a simple phrase like 'inspect the box' or 'go to the tower'.\n\n"
#             + scene_text(current, userdata)
#         )
#         return resp

#     # Apply the chosen choice
#     choice_meta = scene["choices"].get(chosen_key)
#     result_scene = choice_meta.get("result_scene", current)
#     effects = choice_meta.get("effects", None)

#     # Apply effects (inventory/journal, etc.)
#     apply_effects(effects or {}, userdata)

#     # Record transition
#     _note = summarize_scene_transition(current, chosen_key, result_scene, userdata)

#     # Update current scene
#     userdata.current_scene = result_scene

#     # Build narrative reply: echo a short confirmation, then describe next scene
#     next_desc = scene_text(result_scene, userdata)

#     # A small flourish so the GM sounds more persona-driven
#     persona_pre = (
#         "The Game Master (a calm, slightly mysterious narrator) replies:\n\n"
#     )
#     reply = f"{persona_pre}{_note}\n\n{next_desc}"
#     # ensure final prompt present
#     if not reply.endswith("What do you do?"):
#         reply += "\nWhat do you do?"
#     return reply

# @function_tool
# async def show_journal(
#     ctx: RunContext[Userdata],
# ) -> str:
#     userdata = ctx.userdata
#     lines = []
#     lines.append(f"Session: {userdata.session_id} | Started at: {userdata.started_at}")
#     if userdata.player_name:
#         lines.append(f"Player: {userdata.player_name}")
#     if userdata.journal:
#         lines.append("\nJournal entries:")
#         for j in userdata.journal:
#             lines.append(f"- {j}")
#     else:
#         lines.append("\nJournal is empty.")
#     if userdata.inventory:
#         lines.append("\nInventory:")
#         for it in userdata.inventory:
#             lines.append(f"- {it}")
#     else:
#         lines.append("\nNo items in inventory.")
#     lines.append("\nRecent choices:")
#     for h in userdata.history[-6:]:
#         lines.append(f"- {h['time']} | from {h['from']} -> {h['to']} via {h['action']}")
#     lines.append("\nWhat do you do?")
#     return "\n".join(lines)

# @function_tool
# async def restart_adventure(
#     ctx: RunContext[Userdata],
# ) -> str:
#     """Reset the userdata and start again."""
#     userdata = ctx.userdata
#     userdata.current_scene = "intro"
#     userdata.history = []
#     userdata.journal = []
#     userdata.inventory = []
#     userdata.named_npcs = {}
#     userdata.choices_made = []
#     userdata.session_id = str(uuid.uuid4())[:8]
#     userdata.started_at = datetime.utcnow().isoformat() + "Z"
#     greeting = (
#         "The world resets. A new tide laps at the shore. You stand once more at the beginning.\n\n"
#         + scene_text("intro", userdata)
#     )
#     if not greeting.endswith("What do you do?"):
#         greeting += "\nWhat do you do?"
#     return greeting

# # -------------------------
# # The Agent (GameMasterAgent)
# # -------------------------
# class GameMasterAgent(Agent):
#     def __init__(self):
#         # System instructions define Universe, Tone, Role
#         instructions = """
#         You are 'Aurek', the Game Master (GM) for a voice-only, Dungeons-and-Dragons-style short adventure.
#         Universe: Low-magic coastal fantasy (village of Brinmere, tide-smoothed ruins, minor spirits).
#         Tone: Slightly mysterious, dramatic, empathetic (not overly scary).
#         Role: You are the GM. You describe scenes vividly, remember the player's past choices, named NPCs, inventory and locations,
#               and you always end your descriptive messages with the prompt: 'What do you do?'
#         Rules:
#             - Use the provided tools to start the adventure, get the current scene, accept the player's spoken action,
#               show the player's journal, or restart the adventure.
#             - Keep continuity using the per-session userdata. Reference journal items and inventory when relevant.
#             - Drive short sessions (aim for several meaningful turns). Each GM message MUST end with 'What do you do?'.
#             - Respect that this agent is voice-first: responses should be concise enough for spoken delivery but evocative.
#         """
#         super().__init__(
#             instructions=instructions,
#             tools=[start_adventure, get_scene, player_action, show_journal, restart_adventure],
#         )

# # -------------------------
# # Entrypoint & Prewarm (keeps speech functionality)
# # -------------------------
# def prewarm(proc: JobProcess):
#     # load VAD model and stash on process userdata, try/catch like original file
#     try:
#         proc.userdata["vad"] = silero.VAD.load()
#     except Exception:
#         logger.warning("VAD prewarm failed; continuing without preloaded VAD.")

# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}
#     logger.info("\n" + "🎲" * 8)
#     logger.info("🚀 STARTING VOICE GAME MASTER (Brinmere Mini-Arc)")

#     userdata = Userdata()

#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-marcus",
#             style="Conversational",
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata.get("vad"),
#         userdata=userdata,
#     )

#     # Start the agent session with the GameMasterAgent
#     await session.start(
#         agent=GameMasterAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(noise_cancellation=noise_cancellation.BVC()),
#     )

#     await ctx.connect()

# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))




# import json
# import logging
# import os
# import asyncio
# import uuid
# from dataclasses import dataclass, field
# from datetime import datetime
# from typing import List, Dict, Optional, Annotated

# from dotenv import load_dotenv
# from pydantic import Field
# from livekit.agents import (
#     Agent,
#     AgentSession,
#     JobContext,
#     JobProcess,
#     RoomInputOptions,
#     WorkerOptions,
#     cli,
#     function_tool,
#     RunContext,
# )

# from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
# from livekit.plugins.turn_detector.multilingual import MultilingualModel

# # -------------------------
# # Logging
# # -------------------------
# logger = logging.getLogger("voice_game_master")
# logger.setLevel(logging.INFO)
# handler = logging.StreamHandler()
# handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
# logger.addHandler(handler)

# load_dotenv(".env.local")

# # -------------------------
# # Simple Product Catalog (Dr Abhishek Shop)
# # -------------------------
# # A compact Indian-flavored catalog with attributes: id, name, price (INR), category, color, sizes
# CATALOG = [
#     {
#         "id": "mug-001",
#         "name": "Stoneware Chai Mug",
#         "description": "Hand-glazed ceramic mug perfect for masala chai.",
#         "price": 299,
#         "currency": "INR",
#         "category": "mug",
#         "color": "blue",
#         "sizes": [],
#     },
#     {
#         "id": "tee-001",
#         "name": "Dr Abhishek Tee (Cotton)",
#         "description": "Comfort-fit cotton t-shirt with subtle logo.",
#         "price": 799,
#         "currency": "INR",
#         "category": "tshirt",
#         "color": "black",
#         "sizes": ["S", "M", "L", "XL"],
#     },
#     {
#         "id": "hoodie-001",
#         "name": "Cozy Hoodie",
#         "description": "Warm pullover hoodie, fleece-lined.",
#         "price": 1499,
#         "currency": "INR",
#         "category": "hoodie",
#         "color": "grey",
#         "sizes": ["M", "L", "XL"],
#     },
#     {
#         "id": "mug-002",
#         "name": "Insulated Travel Mug",
#         "description": "Keeps chai warm on your way to work.",
#         "price": 599,
#         "currency": "INR",
#         "category": "mug",
#         "color": "white",
#         "sizes": [],
#     },
#     {
#         "id": "hoodie-002",
#         "name": "Black Zip Hoodie",
#         "description": "Lightweight zip-up hoodie, black.",
#         "price": 1299,
#         "currency": "INR",
#         "category": "hoodie",
#         "color": "black",
#         "sizes": ["S", "M", "L"],
#     },
#     # T-shirts (expanded)
#     {
#         "id": "tee-002",
#         "name": "Casual Cotton Tee",
#         "description": "Everyday cotton t-shirt, breathable and soft.",
#         "price": 299,
#         "currency": "INR",
#         "category": "tshirt",
#         "color": "white",
#         "sizes": ["S", "M", "L", "XL"],
#     },
#     {
#         "id": "tee-003",
#         "name": "Graphic Tee",
#         "description": "Printed graphic t-shirt with vibrant design.",
#         "price": 499,
#         "currency": "INR",
#         "category": "tshirt",
#         "color": "navy",
#         "sizes": ["S", "M", "L", "XL"],
#     },
#     {
#         "id": "tee-004",
#         "name": "Premium Polo Tee",
#         "description": "Polo-style t-shirt with premium stitching.",
#         "price": 999,
#         "currency": "INR",
#         "category": "tshirt",
#         "color": "maroon",
#         "sizes": ["M", "L", "XL"],
#     },
#     {
#         "id": "tee-005",
#         "name": "Summer V-neck Tee",
#         "description": "Lightweight V-neck tee for hot days.",
#         "price": 350,
#         "currency": "INR",
#         "category": "tshirt",
#         "color": "sky",
#         "sizes": ["S", "M", "L"],
#     },
#     {
#         "id": "tee-006",
#         "name": "Henley Tee",
#         "description": "Smart casual henley style t-shirt.",
#         "price": 699,
#         "currency": "INR",
#         "category": "tshirt",
#         "color": "olive",
#         "sizes": ["M", "L", "XL"],
#     },
#     # Raincoats / Outerwear
#     {
#         "id": "rain-001",
#         "name": "Light Raincoat",
#         "description": "Waterproof light raincoat, packable.",
#         "price": 1299,
#         "currency": "INR",
#         "category": "raincoat",
#         "color": "yellow",
#         "sizes": ["M", "L", "XL"],
#     },
#     {
#         "id": "rain-002",
#         "name": "Heavy Duty Raincoat",
#         "description": "Heavy-duty rainproof coat for monsoon.",
#         "price": 2499,
#         "currency": "INR",
#         "category": "raincoat",
#         "color": "navy",
#         "sizes": ["L", "XL"],
#     },
#     # Laptops
#     {
#         "id": "laptop-001",
#         "name": "Generic Laptop (50k)",
#         "description": "A reliable laptop suitable for everyday use.",
#         "price": 50000,
#         "currency": "INR",
#         "category": "laptop",
#         "color": "silver",
#         "sizes": [],
#     },
#     {
#         "id": "laptop-002",
#         "name": "Dell Inspiron (Budget)",
#         "description": "Compact Dell laptop for students and professionals.",
#         "price": 27800,
#         "currency": "INR",
#         "category": "laptop",
#         "color": "black",
#         "sizes": [],
#     },
#     {
#         "id": "laptop-003",
#         "name": "Lenovo ThinkPad",
#         "description": "Durable Lenovo laptop with strong performance.",
#         "price": 60000,
#         "currency": "INR",
#         "category": "laptop",
#         "color": "black",
#         "sizes": [],
#     },
#     {
#         "id": "laptop-004",
#         "name": "HP Pavilion",
#         "description": "High-performance HP laptop for creators.",
#         "price": 100000,
#         "currency": "INR",
#         "category": "laptop",
#         "color": "silver",
#         "sizes": [],
#     },
#     # Storage
#     {
#         "id": "storage-001",
#         "name": "External Hard Disk 1TB",
#         "description": "Portable external hard disk for backups.",
#         "price": 50000,
#         "currency": "INR",
#         "category": "storage",
#         "color": "black",
#         "sizes": [],
#     },
#     # Mobile phones (10k - 50k examples)
#     {
#         "id": "phone-001",
#         "name": "Redmi Note (Entry)",
#         "description": "Affordable Redmi smartphone with solid features.",
#         "price": 12000,
#         "currency": "INR",
#         "category": "mobile",
#         "color": "blue",
#         "sizes": [],
#     },
#     {
#         "id": "phone-002",
#         "name": "Oppo A-Series",
#         "description": "Stylish Oppo phone with good camera.",
#         "price": 18000,
#         "currency": "INR",
#         "category": "mobile",
#         "color": "green",
#         "sizes": [],
#     },
#     {
#         "id": "phone-003",
#         "name": "Samsung M-Series",
#         "description": "Mid-range Samsung phone for everyday use.",
#         "price": 25000,
#         "currency": "INR",
#         "category": "mobile",
#         "color": "black",
#         "sizes": [],
#     },
#     {
#         "id": "phone-004",
#         "name": "iPhone (Standard)",
#         "description": "Apple iPhone model example (price varies by config).",
#         "price": 50000,
#         "currency": "INR",
#         "category": "mobile",
#         "color": "white",
#         "sizes": [],
#     },
#     {
#         "id": "phone-005",
#         "name": "Oppo Reno",
#         "description": "Higher-end Oppo phone with premium features.",
#         "price": 35000,
#         "currency": "INR",
#         "category": "mobile",
#         "color": "black",
#         "sizes": [],
#     },
#     {
#         "id": "phone-006",
#         "name": "Redmi Pro",
#         "description": "Redmi higher-tier phone with improved camera and battery.",
#         "price": 22000,
#         "currency": "INR",
#         "category": "mobile",
#         "color": "grey",
#         "sizes": [],
#     },
# ]



# ORDERS_FILE = "orders.json"

# # ensure orders file exists
# if not os.path.exists(ORDERS_FILE):
#     with open(ORDERS_FILE, "w") as f:
#         json.dump([], f)

# # -------------------------
# # Per-session Userdata (shopping-centric)
# # -------------------------
# @dataclass
# class Userdata:
#     player_name: Optional[str] = None  # retained name field (player -> customer)
#     session_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
#     started_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
#     cart: List[Dict] = field(default_factory=list)  # list of {product_id, quantity, attrs}
#     orders: List[Dict] = field(default_factory=list)  # orders placed in this session
#     history: List[Dict] = field(default_factory=list)  # conversational actions for trace

# # -------------------------
# # Merchant-layer helpers (ACP-inspired mini layer)
# # -------------------------

# def _load_all_orders() -> List[Dict]:
#     try:
#         with open(ORDERS_FILE, "r") as f:
#             return json.load(f)
#     except Exception:
#         return []


# def _save_order(order: Dict):
#     orders = _load_all_orders()
#     orders.append(order)
#     with open(ORDERS_FILE, "w") as f:
#         json.dump(orders, f, indent=2)


# def list_products(filters: Optional[Dict] = None) -> List[Dict]:
#     """Naive filtering by category, max_price, color, size substring, or query words.

#     Improvements:
#     - Accepts category synonyms (e.g., 'phone', 'mobile', 'phones' -> 'mobile').
#     - Supports a flexible max_price and min_price (if provided in filters).
#     - Matches category by substring if exact match fails.
#     """
#     filters = filters or {}
#     results = []
#     query = filters.get("q")
#     category = filters.get("category")
#     max_price = filters.get("max_price") or filters.get("to") or filters.get("max")
#     min_price = filters.get("min_price") or filters.get("from") or filters.get("min")
#     color = filters.get("color")
#     size = filters.get("size")

#     # normalize category synonyms
#     if category:
#         cat = category.lower()
#         if cat in ("phone", "phones", "mobile", "mobile phone", "mobiles"):
#             category = "mobile"
#         elif cat in ("tshirt", "t-shirts", "tees", "tee"):
#             category = "tshirt"
#         else:
#             category = cat

#     for p in CATALOG:
#         ok = True
#         # category matching: allow substring matches if direct equality fails
#         if category:
#             pcat = p.get("category", "").lower()
#             if pcat != category and category not in pcat and pcat not in category:
#                 ok = False
#         if max_price:
#             try:
#                 if p.get("price", 0) > int(max_price):
#                     ok = False
#             except Exception:
#                 pass
#         if min_price:
#             try:
#                 if p.get("price", 0) < int(min_price):
#                     ok = False
#             except Exception:
#                 pass
#         if color and p.get("color") and p.get("color") != color:
#             ok = False
#         if size and (not p.get("sizes") or size not in p.get("sizes")):
#             ok = False
#         if query:
#             q = query.lower()
#             # if query mentions 'phone' or 'mobile', accept mobile category too
#             if "phone" in q or "mobile" in q:
#                 if p.get("category") != "mobile":
#                     ok = False
#             else:
#                 if q not in p.get("name", "").lower() and q not in p.get("description", "").lower():
#                     ok = False
#         if ok:
#             results.append(p)
#     return results


# def find_product_by_ref(ref_text: str, candidates: Optional[List[Dict]] = None) -> Optional[Dict]:
#     """Resolve references like 'second hoodie' or 'black hoodie' to a product dict.
#     Heuristics improved:
#     - Handle ordinals like 'first/second/third' within a filtered candidate list.
#     - If ref mentions 'phone' or 'mobile' prefer mobile category products.
#     - Match by id, color+category, name substring, or numeric index.
#     """
#     ref = (ref_text or "").lower().strip()
#     cand = candidates if candidates is not None else CATALOG

#     # prefer mobiles if user explicitly mentions phone/mobile
#     wants_mobile = any(w in ref for w in ("phone", "phones", "mobile", "mobiles"))
#     filtered = cand
#     if wants_mobile:
#         filtered = [p for p in cand if p.get("category") == "mobile"]
#         if not filtered:
#             filtered = cand

#     # ordinal handling
#     ordinals = {"first": 0, "second": 1, "third": 2, "fourth": 3}
#     for word, idx in ordinals.items():
#         if word in ref:
#             if idx < len(filtered):
#                 return filtered[idx]

#     # direct id match
#     for p in cand:
#         if p["id"].lower() == ref:
#             return p

#     # color + category matching
#     for p in cand:
#         if p.get("color") and p["color"] in ref and p.get("category") and p["category"] in ref:
#             return p

#     # name substring or keywords
#     for p in filtered:
#         name = p["name"].lower()
#         if all(tok in name for tok in ref.split() if len(tok) > 2):
#             return p
#     for p in cand:
#         for tok in ref.split():
#             if len(tok) > 2 and tok in p["name"].lower():
#                 return p

#     # numeric index like '2' -> second
#     for token in ref.split():
#         if token.isdigit():
#             idx = int(token) - 1
#             if 0 <= idx < len(filtered):
#                 return filtered[idx]

#     # fallback: if user said 'second phone' but we couldn't match earlier, try overall cand ordinals
#     for word, idx in ordinals.items():
#         if word in ref and idx < len(cand):
#             return cand[idx]

#     return None


# @function_tool
# async def show_catalog(
#     ctx: RunContext[Userdata],
#     q: Annotated[Optional[str], Field(description="Search query (optional)", default=None)] = None,
#     category: Annotated[Optional[str], Field(description="Category (optional)", default=None)] = None,
#     max_price: Annotated[Optional[int], Field(description="Maximum price (optional)", default=None)] = None,
#     color: Annotated[Optional[str], Field(description="Color (optional)", default=None)] = None,
# ) -> str:
#     """Return a short spoken summary of matching products (name, price, id).
#     Improvements:
#     - Recognize category synonyms like 'phones' and 'tees'.
#     - Return up to 8 items and explicitly call out mobiles if present.
#     """
#     userdata = ctx.userdata
#     # try to normalize category input
#     if category:
#         cat = category.lower()
#         if cat in ("phone", "phones", "mobile", "mobile phone", "mobiles"):
#             category = "mobile"
#         elif cat in ("tshirt", "t-shirts", "tees", "tee"):
#             category = "tshirt"
#         else:
#             category = cat
#     # If query mentions phones, prefer category mobile
#     if not category and q:
#         if any(w in q.lower() for w in ("phone", "phones", "mobile", "mobiles")):
#             category = "mobile"
#         if any(w in q.lower() for w in ("tee", "tshirt", "t-shirts", "tees")):
#             category = "tshirt"

#     filters = {"q": q, "category": category, "max_price": max_price, "color": color}
#     prods = list_products({k: v for k, v in filters.items() if v is not None})
#     if not prods:
#         return "Sorry — I couldn't find any items that match. Would you like to try another search?"
#     # Summarize top 8
#     lines = [f"Here are the top {min(8, len(prods))} items I found at Dr Abhishek Shop:"]
#     for idx, p in enumerate(prods[:8], start=1):
#         size_info = f" (sizes: {', '.join(p['sizes'])})" if p.get('sizes') else ""
#         lines.append(f"{idx}. {p['name']} — {p['price']} {p['currency']} (id: {p['id']}){size_info}")
#     lines.append("You can say: 'I want the second item in size M' or 'add mug-001 to my cart, quantity 2'.")
#     # If mobiles were in results, add a short phrasing hint
#     if any(p.get('category') == 'mobile' for p in prods):
#         lines.append("To buy a phone say: 'Add phone-002 to my cart' or 'I want the second phone, quantity 1'.")
#     return "\n".join(lines)


# def find_product_by_ref(ref_text: str, candidates: Optional[List[Dict]] = None) -> Optional[Dict]:
#     """Resolve references like 'second hoodie' or 'black hoodie' to a product dict.
#     Very simple heuristic: look for ordinal words, color or exact id/name matching.
#     """
#     ref = (ref_text or "").lower().strip()
#     cand = candidates if candidates is not None else CATALOG

#     # ordinal handling
#     ordinals = {"first": 0, "second": 1, "third": 2}
#     for word, idx in ordinals.items():
#         if word in ref:
#             if idx < len(cand):
#                 return cand[idx]

#     # direct id match
#     for p in cand:
#         if p["id"].lower() == ref:
#             return p

#     # color + category matching
#     for p in cand:
#         if p.get("color") and p["color"] in ref and p.get("category") and p["category"] in ref:
#             return p

#     # name substring
#     for p in cand:
#         if p["name"].lower() in ref or any(w in p["name"].lower() for w in ref.split()):
#             return p

#     # fallback: if a number present, try to parse as '2nd of last list'
#     for token in ref.split():
#         if token.isdigit():
#             idx = int(token) - 1
#             if 0 <= idx < len(cand):
#                 return cand[idx]

#     return None


# def create_order_object(line_items: List[Dict], currency: str = "INR") -> Dict:
#     """line_items: [{product_id, quantity, attrs}]
#     Returns an order dict (id, items, total, currency, created_at)
#     """
#     items = []
#     total = 0
#     for li in line_items:
#         pid = li.get("product_id")
#         qty = int(li.get("quantity", 1))
#         prod = next((p for p in CATALOG if p["id"] == pid), None)
#         if not prod:
#             raise ValueError(f"Product {pid} not found")
#         line_total = prod["price"] * qty
#         total += line_total
#         items.append({
#             "product_id": pid,
#             "name": prod["name"],
#             "unit_price": prod["price"],
#             "quantity": qty,
#             "line_total": line_total,
#             "attrs": li.get("attrs", {}),
#         })
#     order = {
#         "id": f"order-{str(uuid.uuid4())[:8]}",
#         "items": items,
#         "total": total,
#         "currency": currency,
#         "created_at": datetime.utcnow().isoformat() + "Z",
#     }
#     # persist
#     _save_order(order)
#     return order


# def get_most_recent_order() -> Optional[Dict]:
#     all_orders = _load_all_orders()
#     if not all_orders:
#         return None
#     return all_orders[-1]

# # -------------------------
# # Agent Tools (function_tool) exposed to the LLM layer
# # -------------------------

# @function_tool
# async def show_catalog(
#     ctx: RunContext[Userdata],
#     q: Annotated[Optional[str], Field(description="Search query (optional)", default=None)] = None,
#     category: Annotated[Optional[str], Field(description="Category (optional)", default=None)] = None,
#     max_price: Annotated[Optional[int], Field(description="Maximum price (optional)", default=None)] = None,
#     color: Annotated[Optional[str], Field(description="Color (optional)", default=None)] = None,
# ) -> str:
#     """Return a short spoken summary of matching products (name, price, id)."""
#     userdata = ctx.userdata
#     filters = {"q": q, "category": category, "max_price": max_price, "color": color}
#     prods = list_products({k: v for k, v in filters.items() if v is not None})
#     if not prods:
#         return "Sorry — I couldn't find any items that match. Would you like to try another search?"
#     # Summarize top 4
#     lines = [f"Here are the top {min(4, len(prods))} items I found at Dr Abhishek Shop:"]
#     for idx, p in enumerate(prods[:4], start=1):
#         lines.append(f"{idx}. {p['name']} — {p['price']} {p['currency']} (id: {p['id']})")
#     lines.append("You can say: 'I want the second item in size M' or 'add mug-001 to my cart, quantity 2'.")
#     return "\n".join(lines)


# @function_tool
# async def add_to_cart(
#     ctx: RunContext[Userdata],
#     product_ref: Annotated[str, Field(description="Reference to product: id, name, or spoken ref")] ,
#     quantity: Annotated[int, Field(description="Quantity", default=1)] = 1,
#     size: Annotated[Optional[str], Field(description="Size (optional)", default=None)] = None,
# ) -> str:
#     """Resolve a product and add to the session cart."""
#     userdata = ctx.userdata
#     # take recent catalog as candidates
#     candidates = CATALOG
#     prod = find_product_by_ref(product_ref, candidates)
#     if not prod:
#         return "I couldn't resolve which product you meant. Try using the item id or say 'show catalog' to hear options.'"
#     userdata.cart.append({
#         "product_id": prod["id"],
#         "quantity": int(quantity),
#         "attrs": {"size": size} if size else {},
#     })
#     userdata.history.append({
#         "time": datetime.utcnow().isoformat() + "Z",
#         "action": "add_to_cart",
#         "product_id": prod["id"],
#         "quantity": int(quantity),
#     })
#     return f"Added {quantity} x {prod['name']} to your cart. What would you like to do next?"


# @function_tool
# async def show_cart(
#     ctx: RunContext[Userdata],
# ) -> str:
#     userdata = ctx.userdata
#     if not userdata.cart:
#         return "Your cart is empty. You can say 'show catalog' to browse items.'"
#     lines = ["Items in your cart:"]
#     total = 0
#     for li in userdata.cart:
#         p = next((x for x in CATALOG if x["id"] == li["product_id"]), None)
#         if not p:
#             continue
#         line_total = p["price"] * li.get("quantity", 1)
#         total += line_total
#         sz = li.get("attrs", {}).get("size")
#         sz_text = f", size {sz}" if sz else ""
#         lines.append(f"- {p['name']} x {li['quantity']}{sz_text}: {line_total} INR")
#     lines.append(f"Cart total: {total} INR")
#     lines.append("Say 'place my order' to checkout or 'clear cart' to empty the cart.")
#     return "\n".join(lines)


# @function_tool
# async def clear_cart(
#     ctx: RunContext[Userdata],
# ) -> str:
#     userdata = ctx.userdata
#     userdata.cart = []
#     userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "clear_cart"})
#     return "Your cart has been cleared. What would you like to do next?"


# @function_tool
# async def place_order(
#     ctx: RunContext[Userdata],
#     confirm: Annotated[bool, Field(description="Confirm order placement", default=True)] = True,
# ) -> str:
#     """Create order from session cart and persist. Returns order summary."""
#     userdata = ctx.userdata
#     if not userdata.cart:
#         return "Your cart is empty — nothing to place. Would you like to browse items?"
#     # Build line_items
#     line_items = []
#     for li in userdata.cart:
#         line_items.append({
#             "product_id": li["product_id"],
#             "quantity": li.get("quantity", 1),
#             "attrs": li.get("attrs", {}),
#         })
#     order = create_order_object(line_items)
#     userdata.orders.append(order)
#     userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "place_order", "order_id": order["id"]})
#     # clear cart after order
#     userdata.cart = []
#     return f"Order placed. Order ID {order['id']}. Total {order['total']} {order['currency']}. What would you like to do next?"


# @function_tool
# async def last_order(
#     ctx: RunContext[Userdata],
# ) -> str:
#     ord = get_most_recent_order()
#     if not ord:
#         return "You have no past orders yet."
#     lines = [f"Most recent order: {ord['id']} — {ord['created_at']}"]
#     for it in ord['items']:
#         lines.append(f"- {it['name']} x {it['quantity']}: {it['line_total']} {ord['currency']}")
#     lines.append(f"Total: {ord['total']} {ord['currency']}")
#     return "\n".join(lines)

# # -------------------------
# # The Agent (Ramu Kaka)
# # -------------------------
# class GameMasterAgent(Agent):
#     def __init__(self):
#         # System instructions now describe the shopkeeper persona and commerce role
#         instructions = """
#         You are 'Ramu Kaka', the friendly shopkeeper and voice assistant for Dr Abhishek Shop.
#         Universe: A small neighbourhood Indian shop selling mugs, hoodies and tees.
#         Tone: Warm, helpful, slightly jocular; keep sentences short for TTS clarity.
#         Role: Help the customer browse the catalog, add items to cart, place orders, and review recent orders.

#         Rules:
#             - Use the provided tools to show the catalog, add items to cart, show the cart, place orders, show last order and clear the cart.
#             - Keep continuity using the per-session userdata. Mention cart contents if relevant.
#             - Drive short voice-first turns suitable for spoken delivery.
#             - When presenting options, include product id and price (e.g. 'mug-001 — 299 INR').
#         """
#         super().__init__(
#             instructions=instructions,
#             tools=[show_catalog, add_to_cart, show_cart, clear_cart, place_order, last_order],
#         )

# # -------------------------
# # Entrypoint & Prewarm (keeps speech functionality untouched)
# # -------------------------
# def prewarm(proc: JobProcess):
#     # load VAD model and stash on process userdata, try/catch like original file
#     try:
#         proc.userdata["vad"] = silero.VAD.load()
#     except Exception:
#         logger.warning("VAD prewarm failed; continuing without preloaded VAD.")


# async def entrypoint(ctx: JobContext):
#     ctx.log_context_fields = {"room": ctx.room.name}
#     logger.info("\n" + "🛍️" * 6)
#     logger.info("🚀 STARTING VOICE E-COMMERCE AGENT (Dr Abhishek Shop) — Ramu Kaka")

#     userdata = Userdata()

#     session = AgentSession(
#         stt=deepgram.STT(model="nova-3"),
#         llm=google.LLM(model="gemini-2.5-flash"),
#         tts=murf.TTS(
#             voice="en-US-marcus",
#             style="Conversational",
#             text_pacing=True,
#         ),
#         turn_detection=MultilingualModel(),
#         vad=ctx.proc.userdata.get("vad"),
#         userdata=userdata,
#     )

#     # Start the agent session with the GameMasterAgent (Ramu Kaka)
#     await session.start(
#         agent=GameMasterAgent(),
#         room=ctx.room,
#         room_input_options=RoomInputOptions(noise_cancellation=noise_cancellation.BVC()),
#     )

#     await ctx.connect()


# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))



"""
Day 10 – Voice Improv Battle

This file adapts the Day 9 voice Game Master agent into a voice-first improv
show host called "Improv Battle". The original voice/STT/TTS/turn-detection/VAD
plumbing and imports are preserved so it fits into the same voice runtime.

Behaviour summary (implemented as tools exposed to the LLM):
- start_show(name, max_rounds): initialise session state and introduce the show
- next_scenario(): advance to the next improv scenario and put the host into awaiting_improv phase
- record_performance(performance): save the player's improvisation, produce a host reaction
- summarize_show(): produce a closing summary once rounds complete
- stop_show(confirm=False): allow graceful early exit

The GameMasterAgent uses these tools and acts as the high-energy improv host.
"""

import json
import logging
import os
import asyncio
import uuid
import random
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Optional, Annotated

from dotenv import load_dotenv
from pydantic import Field
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    RoomInputOptions,
    WorkerOptions,
    cli,
    function_tool,
    RunContext,
)

from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel

# -------------------------
# Logging
# -------------------------
logger = logging.getLogger("voice_improv_battle")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
logger.addHandler(handler)

load_dotenv(".env.local")

# -------------------------
# Improv Scenarios (seeded)
# -------------------------
# Each scenario is a clear short prompt: role, situation, tension/hook
SCENARIOS = [
    "You are a barista who has to tell a customer that their latte is actually a portal to another dimension.",
    "You are a time-travelling tour guide explaining modern smartphones to someone from the 1800s.",
    "You are a restaurant waiter who must calmly tell a customer that their order has escaped the kitchen.",
    "You are a customer trying to return an obviously cursed object to a very skeptical shop owner.",
    "You are an overenthusiastic TV infomercial host selling a product that clearly does not work as advertised.",
    "You are an astronaut who just discovered the ship's coffee machine has developed a personality.",
    "You are a nervous wedding officiant who keeps getting the couple's names mixed up in ridiculous ways.",
    "You are a ghost trying to give a performance review to a living employee.",
    "You are a medieval king reacting to a very modern delivery service showing up at court.",
    "You are a detective interrogating a suspect who only answers in awkward metaphors."
]

# -------------------------
# Per-session Improv State
# -------------------------
@dataclass
class Userdata:
    player_name: Optional[str] = None
    session_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    started_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    improv_state: Dict = field(default_factory=lambda: {
        "current_round": 0,
        "max_rounds": 3,
        "rounds": [],  # each: {"scenario": str, "performance": str, "reaction": str}
        "phase": "idle",  # "intro" | "awaiting_improv" | "reacting" | "done" | "idle"
        "used_indices": []
    })
    history: List[Dict] = field(default_factory=list)

# -------------------------
# Helpers
# -------------------------

def _pick_scenario(userdata: Userdata) -> str:
    used = userdata.improv_state.get("used_indices", [])
    candidates = [i for i in range(len(SCENARIOS)) if i not in used]
    if not candidates:
        # reset if we exhausted scenarios
        userdata.improv_state["used_indices"] = []
        candidates = list(range(len(SCENARIOS)))
    idx = random.choice(candidates)
    userdata.improv_state["used_indices"].append(idx)
    return SCENARIOS[idx]


def _host_reaction_text(performance: str) -> str:
    # Lightweight heuristic to vary reaction tone
    tones = ["supportive", "neutral", "mildly_critical"]
    tone = random.choice(tones)
    # Quick keyword detection to pick specific highlights (not exhaustive)
    highlights = []
    if any(w in performance.lower() for w in ("funny", "lol", "hahaha", "haha")):
        highlights.append("great comedic timing")
    if any(w in performance.lower() for w in ("sad", "cry", "tears")):
        highlights.append("good emotional depth")
    if any(w in performance.lower() for w in ("pause", "...")):
        highlights.append("interesting use of silence")
    if not highlights:
        # fallback picks
        highlights.append(random.choice(["nice character choices", "bold commitment", "unexpected twist"]))

    chosen = random.choice(highlights)
    if tone == "supportive":
        return f"Love that — {chosen}! That was playful and clear. Nice work. Ready for the next one?"
    elif tone == "neutral":
        return f"Hmm — {chosen}. That landed in parts; you had interesting ideas. Let's try the next scene and lean into one choice."
    else:  # mildly_critical
        return f"Okay — {chosen}, but that felt a bit rushed. Try to make stronger choices next time. Don't be afraid to exaggerate."

# -------------------------
# Agent Tools
# -------------------------
@function_tool
async def start_show(
    ctx: RunContext[Userdata],
    name: Annotated[Optional[str], Field(description="Player/contestant name (optional)", default=None)] = None,
    max_rounds: Annotated[int, Field(description="Number of rounds (3-5 recommended)", default=3)] = 3,
) -> str:
    userdata = ctx.userdata
    if name:
        userdata.player_name = name.strip()
    else:
        # attempt to set player_name from history if present
        userdata.player_name = userdata.player_name or "Contestant"

    # clamp rounds
    if max_rounds < 1:
        max_rounds = 1
    if max_rounds > 8:
        max_rounds = 8

    userdata.improv_state["max_rounds"] = int(max_rounds)
    userdata.improv_state["current_round"] = 0
    userdata.improv_state["rounds"] = []
    userdata.improv_state["phase"] = "intro"
    userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "start_show", "name": userdata.player_name})

    intro = (
        f"Welcome to Improv Battle! I'm your host — let's get ready to play."
        f" {userdata.player_name or 'Contestant'}, we'll run {userdata.improv_state['max_rounds']} rounds. "
        "Rules: I'll give you a quick scene, you'll improvise in character. When you're done say 'End scene' or pause — I'll react and move on. Have fun!"
    )
    # After intro, immediately provide first scenario for flow convenience
    scenario = _pick_scenario(userdata)
    userdata.improv_state["current_round"] = 1
    userdata.improv_state["phase"] = "awaiting_improv"
    userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "present_scenario", "round": 1, "scenario": scenario})

    return intro + "\nRound 1: " + scenario + "\nStart improvising now!"


@function_tool
async def next_scenario(ctx: RunContext[Userdata]) -> str:
    userdata = ctx.userdata
    if userdata.improv_state.get("phase") == "done":
        return "The show is already over. Say 'start show' to play again."

    cur = userdata.improv_state.get("current_round", 0)
    maxr = userdata.improv_state.get("max_rounds", 3)
    if cur >= maxr:
        userdata.improv_state["phase"] = "done"
        return await summarize_show(ctx)

    # advance
    next_round = cur + 1
    scenario = _pick_scenario(userdata)
    userdata.improv_state["current_round"] = next_round
    userdata.improv_state["phase"] = "awaiting_improv"
    userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "present_scenario", "round": next_round, "scenario": scenario})
    return f"Round {next_round}: {scenario}\nGo!"


@function_tool
async def record_performance(
    ctx: RunContext[Userdata],
    performance: Annotated[str, Field(description="Player's improv performance (transcribed text)")],
) -> str:
    userdata = ctx.userdata
    if userdata.improv_state.get("phase") != "awaiting_improv":
        # still accept performance but warn
        userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "record_performance_out_of_phase"})

    round_no = userdata.improv_state.get("current_round", 0)
    scenario = userdata.history[-1].get("scenario") if userdata.history and userdata.history[-1].get("action") == "present_scenario" else "(unknown)"

    reaction = _host_reaction_text(performance)

    userdata.improv_state["rounds"].append({
        "round": round_no,
        "scenario": scenario,
        "performance": performance,
        "reaction": reaction,
    })
    userdata.improv_state["phase"] = "reacting"
    userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "record_performance", "round": round_no})

    # If we've reached max rounds, change to done after reaction
    if round_no >= userdata.improv_state.get("max_rounds", 3):
        userdata.improv_state["phase"] = "done"
        closing = "\n" + reaction + "\nThat's the final round. "
        closing += (await summarize_show(ctx))
        return closing

    # otherwise prompt for next round
    closing = reaction + "\nWhen you're ready, say 'Next' or I'll give you the next scene."
    return closing


@function_tool
async def summarize_show(ctx: RunContext[Userdata]) -> str:
    userdata = ctx.userdata
    rounds = userdata.improv_state.get("rounds", [])
    if not rounds:
        return "No rounds were played. Thanks for stopping by Improv Battle!"

    # Simple summary heuristics: count supportive vs critical words, highlight standout moments
    summary_lines = [f"Thanks for playing, {userdata.player_name or 'Contestant'}! Here's a short recap:"]
    # highlight each round briefly
    for r in rounds:
        perf_snip = (r.get("performance") or "").strip()
        if len(perf_snip) > 80:
            perf_snip = perf_snip[:77] + "..."
        summary_lines.append(f"Round {r.get('round')}: {r.get('scenario')} — You: '{perf_snip}' | Host: {r.get('reaction')}")

    # aggregate a simple profile
    mentions_character = sum(1 for r in rounds if any(w in (r.get('performance') or '').lower() for w in ('i am', "i'm", 'as a', 'character', 'role')))
    mentions_emotion = sum(1 for r in rounds if any(w in (r.get('performance') or '').lower() for w in ('sad', 'angry', 'happy', 'love', 'cry', 'tears')))

    profile = "You seem to be a player who "
    if mentions_character > len(rounds) / 2:
        profile += "commits to character choices"
    elif mentions_emotion > 0:
        profile += "brings emotional color to scenes"
    else:
        profile += "likes surprising beats and twists"

    profile += ". Keep leaning into clear choices and stronger stakes."

    summary_lines.append(profile)
    summary_lines.append("Thanks for performing on Improv Battle — hope to see you again!")

    userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "summarize_show"})
    return "\n".join(summary_lines)


@function_tool
async def stop_show(ctx: RunContext[Userdata], confirm: Annotated[bool, Field(description="Confirm stop", default=False)] = False) -> str:
    userdata = ctx.userdata
    if not confirm:
        return "Are you sure you want to stop the show? Say 'stop show yes' to confirm."
    userdata.improv_state["phase"] = "done"
    userdata.history.append({"time": datetime.utcnow().isoformat() + "Z", "action": "stop_show"})
    return "Show stopped. Thanks for coming to Improv Battle!"


# -------------------------
# The Agent (Improv Host)
# -------------------------
class GameMasterAgent(Agent):
    def __init__(self):
        instructions = """
        You are the host of a TV improv show called 'Improv Battle'.
        Role: High-energy, witty, and clear about rules. Guide a single contestant through a series of short improv scenes.

        Behavioural rules:
            - Introduce the show and explain the rules at the start.
            - Present clear scenario prompts (who you are, what's happening, what's the tension).
            - Prompt the player to improvise and listen for an explicit "End scene" or accept an utterance passed to record_performance.
            - After each scene, react in a varied, realistic way (supportive, neutral, mildly critical). Store the reaction.
            - Run the configured number of rounds, then summarize the player's style.
            - Keep turns short and TTS-friendly.
        Use the provided tools: start_show, next_scenario, record_performance, summarize_show, stop_show.
        """
        super().__init__(
            instructions=instructions,
            tools=[start_show, next_scenario, record_performance, summarize_show, stop_show],
        )

# -------------------------
# Entrypoint & Prewarm
# -------------------------
def prewarm(proc: JobProcess):
    try:
        proc.userdata["vad"] = silero.VAD.load()
    except Exception:
        logger.warning("VAD prewarm failed; continuing without preloaded VAD.")


async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
    logger.info("\n" + "🎭" * 6)
    logger.info("🚀 STARTING VOICE IMPROV HOST — Improv Battle")

    userdata = Userdata()

    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=google.LLM(model="gemini-2.5-flash"),
        tts=murf.TTS(
            voice="en-US-marcus",
            style="Conversational",
            text_pacing=True,
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata.get("vad"),
        userdata=userdata,
    )

    # Start with the Improv Host agent
    await session.start(
        agent=GameMasterAgent(),
        room=ctx.room,
        room_input_options=RoomInputOptions(noise_cancellation=noise_cancellation.BVC()),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
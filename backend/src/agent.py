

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
"""
Day 7 – Food & Grocery Ordering Voice Agent (SQLite) - Indian Context
- Uses SQLite DB 'order_db.sqlite'
- Seeds Indian catalog (Amul, Tata, Britannia, etc.)
- Tools:
    - find_item (search catalog)
    - add_to_cart / remove_from_cart / update_cart / show_cart
    - add_recipe (ingredients for Chai, Maggi, etc.)
    - place_order (Trigger auto-status update simulation)
    - cancel_order (New Feature)
    - get_order_status / order_history
- Auto-simulation: Status updates every 5 seconds in background.
"""

import json
import logging
import os
import sqlite3
import uuid
import asyncio
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional, Annotated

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
logger = logging.getLogger("food_agent_sqlite")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
logger.addHandler(handler)

load_dotenv(".env.local")

# -------------------------
# DB config & seeding
# -------------------------
DB_FILE = "order_db.sqlite"


def get_db_path() -> str:
    """Return absolute path for the DB file. If __file__ is not defined (interactive), fall back to cwd."""
    try:
        base = os.path.abspath(os.path.dirname(__file__))
    except NameError:
        base = os.getcwd()
    # ensure directory exists
    if not os.path.isdir(base):
        os.makedirs(base, exist_ok=True)
    return os.path.join(base, DB_FILE)


def get_conn():
    path = get_db_path()
    # check_same_thread=False required for async background tasks accessing DB
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def seed_database():
    """Create tables and seed the Indian catalog if empty."""
    try:
        conn = get_conn()
        cur = conn.cursor()

        # Create catalog table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS catalog (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT,
                price REAL NOT NULL,
                brand TEXT,
                size TEXT,
                units TEXT,
                tags TEXT -- JSON encoded list
            )
        """)

        # Orders table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                timestamp TEXT,
                total REAL,
                customer_name TEXT,
                address TEXT,
                status TEXT DEFAULT 'received',
                created_at TEXT DEFAULT (datetime('now')),
                updated_at TEXT DEFAULT (datetime('now'))
            )
        """)

        # Order items
        cur.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id TEXT,
                item_id TEXT,
                name TEXT,
                unit_price REAL,
                quantity INTEGER,
                notes TEXT,
                FOREIGN KEY(order_id) REFERENCES orders(order_id) ON DELETE CASCADE
            )
        """)

        # Check if catalog empty
        cur.execute("SELECT COUNT(1) FROM catalog")
        if cur.fetchone()[0] == 0:
            catalog = [
                # Dairy
                ("milk-amul-1l", "Amul Taaza Milk", "Dairy", 72.00, "Amul", "1L", "pack", json.dumps(["dairy", "essential"])),
                ("paneer-200g", "Amul Malai Paneer", "Dairy", 95.00, "Amul", "200g", "pack", json.dumps(["dairy", "protein", "veg"])),
                ("butter-100g", "Amul Butter", "Dairy", 58.00, "Amul", "100g", "pack", json.dumps(["dairy"])),
                ("curd-400g", "Mother Dairy Dahi", "Dairy", 40.00, "Mother Dairy", "400g", "cup", json.dumps(["dairy"])),
                
                # Staples/Pantry
                ("atta-5kg", "Aashirvaad Whole Wheat Atta", "Staples", 245.00, "Aashirvaad", "5kg", "bag", json.dumps(["flour", "roti"])),
                ("rice-basmati-1kg", "India Gate Basmati Rice", "Staples", 160.00, "India Gate", "1kg", "bag", json.dumps(["rice", "premium"])),
                ("dal-toor-1kg", "Tata Sampann Toor Dal", "Staples", 185.00, "Tata", "1kg", "pack", json.dumps(["protein", "dal"])),
                ("salt-1kg", "Tata Salt", "Staples", 28.00, "Tata", "1kg", "pack", json.dumps(["essential"])),
                ("sugar-1kg", "Madhur Sugar", "Staples", 60.00, "Madhur", "1kg", "pack", json.dumps(["sweet"])),
                
                # Snacks & Instant
                ("maggi-masala", "Maggi 2-Minute Noodles", "Instant Food", 14.00, "Nestle", "70g", "pack", json.dumps(["snack", "noodles"])),
                ("biscuits-marie", "Britannia Marie Gold", "Snacks", 35.00, "Britannia", "250g", "pack", json.dumps(["tea-time"])),
                ("chips-lays", "Lays Magic Masala", "Snacks", 20.00, "Lays", "50g", "pack", json.dumps(["snack", "spicy"])),
                ("tea-250g", "Red Label Tea", "Beverages", 140.00, "Brooke Bond", "250g", "pack", json.dumps(["chai", "tea"])),
                
                # Veggies (Market Price estimates)
                ("potato-1kg", "Fresh Potatoes", "Vegetables", 40.00, "", "1kg", "kg", json.dumps(["veg"])),
                ("onion-1kg", "Fresh Onions", "Vegetables", 55.00, "", "1kg", "kg", json.dumps(["veg"])),
                ("tomato-1kg", "Fresh Tomatoes", "Vegetables", 60.00, "", "1kg", "kg", json.dumps(["veg"])),
                ("ginger-100g", "Fresh Ginger", "Vegetables", 20.00, "", "100g", "g", json.dumps(["veg", "chai"])),
            ]
            cur.executemany("""
                INSERT INTO catalog (id, name, category, price, brand, size, units, tags)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, catalog)
            conn.commit()
            logger.info(f"✅ Seeded Indian catalog into {get_db_path()}")

        conn.close()
    except Exception as e:
        logger.exception("Failed to seed database: %s", e)


# Seed DB on import/run (safe to call multiple times)
seed_database()

# -------------------------
# In-memory per-session cart
# -------------------------
@dataclass
class CartItem:
    item_id: str
    name: str
    unit_price: float
    quantity: int = 1
    notes: str = ""

@dataclass
class Userdata:
    cart: List[CartItem] = field(default_factory=list)
    customer_name: Optional[str] = None

# -------------------------
# DB Helpers
# -------------------------

def find_catalog_item_by_id_db(item_id: str) -> Optional[dict]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM catalog WHERE LOWER(id) = LOWER(?) LIMIT 1", (item_id,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    record = dict(row)
    try:
        record["tags"] = json.loads(record.get("tags") or "[]")
    except Exception:
        record["tags"] = []
    return record


def search_catalog_by_name_db(query: str) -> List[dict]:
    q = f"%{query.lower()}%"
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM catalog
        WHERE LOWER(name) LIKE ? OR LOWER(tags) LIKE ?
        LIMIT 50
    """, (q, q))
    rows = cur.fetchall()
    conn.close()
    results = []
    for r in rows:
        rec = dict(r)
        try:
            rec["tags"] = json.loads(rec.get("tags") or "[]")
        except Exception:
            rec["tags"] = []
        results.append(rec)
    return results


def insert_order_db(order_id: str, timestamp: str, total: float, customer_name: str, address: str, status: str, items: List[CartItem]):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO orders (order_id, timestamp, total, customer_name, address, status, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))
    """, (order_id, timestamp, total, customer_name, address, status))
    for ci in items:
        cur.execute("""
            INSERT INTO order_items (order_id, item_id, name, unit_price, quantity, notes)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (order_id, ci.item_id, ci.name, ci.unit_price, ci.quantity, ci.notes))
    conn.commit()
    conn.close()


def get_order_db(order_id: str) -> Optional[dict]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders WHERE order_id = ? LIMIT 1", (order_id,))
    o = cur.fetchone()
    if not o:
        conn.close()
        return None
    order = dict(o)
    cur.execute("SELECT * FROM order_items WHERE order_id = ?", (order_id,))
    items = [dict(r) for r in cur.fetchall()]
    conn.close()
    order["items"] = items
    return order


def list_orders_db(limit: int = 10, customer_name: Optional[str] = None) -> List[dict]:
    conn = get_conn()
    cur = conn.cursor()
    if customer_name:
        cur.execute("SELECT * FROM orders WHERE LOWER(customer_name) = LOWER(?) ORDER BY created_at DESC LIMIT ?", (customer_name, limit))
    else:
        cur.execute("SELECT * FROM orders ORDER BY created_at DESC LIMIT ?", (limit,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def update_order_status_db(order_id: str, new_status: str) -> bool:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE orders SET status = ?, updated_at = datetime('now') WHERE order_id = ?", (new_status, order_id))
    changed = cur.rowcount
    conn.commit()
    conn.close()
    return changed > 0

# -------------------------
# LOGIC & ASYNC SIMULATION
# -------------------------

# Recipe map for "Add Recipe" tool
RECIPE_MAP = {
    "chai": ["milk-amul-1l", "tea-250g", "sugar-1kg", "ginger-100g"],
    "paneer butter masala": ["paneer-200g", "butter-100g", "tomato-1kg"],
    "maggi": ["maggi-masala"],
    "dal chawal": ["dal-toor-1kg", "rice-basmati-1kg"],
}

# Intelligent ingredient inference helpers
import re

_NUMBER_WORDS = {
    'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
    'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10
}

def _parse_servings_from_text(text: str) -> int:
    """Try to extract servings/quantity from informal text like 'for two people' or 'for 3'. Default 1."""
    text = (text or "").lower()
    m = re.search(r"for\s+(\d+)\s*(?:people|person|servings)?", text)
    if m:
        try:
            return max(1, int(m.group(1)))
        except Exception:
            pass
    for word, num in _NUMBER_WORDS.items():
        if f"for {word}" in text:
            return num
    return 1


def _infer_items_from_tags(query: str, max_results: int = 6) -> List[str]:
    """Try to infer catalog items by matching query words to tags in the catalog. Returns list of item_ids."""
    words = re.findall(r"\w+", (query or "").lower())
    found = []
    conn = get_conn()
    cur = conn.cursor()
    for w in words:
        if len(found) >= max_results:
            break
        q = f"%\"{w}\"%"
        cur.execute("SELECT * FROM catalog WHERE LOWER(tags) LIKE ? OR LOWER(name) LIKE ? LIMIT 10", (q, f"%{w}%"))
        rows = cur.fetchall()
        for r in rows:
            rid = r["id"]
            if rid not in found:
                found.append(rid)
                if len(found) >= max_results:
                    break
    conn.close()
    return found

STATUS_FLOW = ["received", "confirmed", "shipped", "out_for_delivery", "delivered"]


async def simulate_delivery_flow(order_id: str):
    """
    Background task: automatically advances order status every 5 seconds.
    Flow: received -> confirmed -> shipped -> out_for_delivery -> delivered
    """
    logger.info(f"🔄 [Simulation] Started tracking simulation for {order_id}")

    # initial wait
    await asyncio.sleep(5)

    # Loop through statuses starting from index 1 (confirmed)
    for next_status in STATUS_FLOW[1:]:
        # Check if order was cancelled in the meantime
        curr_order = get_order_db(order_id)
        if curr_order and curr_order.get("status") == "cancelled":
            logger.info(f"🛑 [Simulation] Order {order_id} was cancelled. Stopping simulation.")
            return

        update_order_status_db(order_id, next_status)
        logger.info(f"🚚 [Simulation] Order {order_id} updated to '{next_status}'")
        await asyncio.sleep(5)

    logger.info(f"✅ [Simulation] Order {order_id} simulation complete (Delivered).")


def cart_total(cart: List[CartItem]) -> float:
    return round(sum(ci.unit_price * ci.quantity for ci in cart), 2)

# -------------------------
# AGENT TOOLS
# -------------------------
@function_tool
async def find_item(
    ctx: RunContext[Userdata],
    query: Annotated[str, Field(description="Name or partial name of item (e.g., 'milk', 'paneer')")],
) -> str:
    matches = search_catalog_by_name_db(query)
    if not matches:
        return f"No items found matching '{query}'. Try generic names like 'milk' or 'rice'."
    lines = []
    for it in matches[:10]:
        lines.append(f"- {it['name']} (id: {it['id']}) — ₹{it['price']:.2f} — {it.get('size','')}")
    return "Found:\n" + "\n".join(lines)


@function_tool
async def add_to_cart(
    ctx: RunContext[Userdata],
    item_id: Annotated[str, Field(description="Catalog item id")],
    quantity: Annotated[int, Field(description="Quantity", default=1)] = 1,
    notes: Annotated[str, Field(description="Optional notes")] = "",
) -> str:
    item = find_catalog_item_by_id_db(item_id)
    if not item:
        return f"Item id '{item_id}' not found."

    for ci in ctx.userdata.cart:
        if ci.item_id.lower() == item_id.lower():
            ci.quantity += quantity
            if notes:
                ci.notes = notes
            total = cart_total(ctx.userdata.cart)
            return f"Updated '{ci.name}' quantity to {ci.quantity}. Cart total: \u20B9{total:.2f}"

    ci = CartItem(item_id=item["id"], name=item["name"], unit_price=float(item["price"]), quantity=quantity, notes=notes)
    ctx.userdata.cart.append(ci)
    total = cart_total(ctx.userdata.cart)
    return f"Added {quantity} x '{item['name']}' to cart. Cart total: \u20B9{total:.2f}"


@function_tool
async def remove_from_cart(
    ctx: RunContext[Userdata],
    item_id: Annotated[str, Field(description="Catalog item id to remove")],
) -> str:
    before = len(ctx.userdata.cart)
    ctx.userdata.cart = [ci for ci in ctx.userdata.cart if ci.item_id.lower() != item_id.lower()]
    after = len(ctx.userdata.cart)
    if before == after:
        return f"Item '{item_id}' was not in your cart."
    total = cart_total(ctx.userdata.cart)
    return f"Removed item '{item_id}' from cart. Cart total: \u20B9{total:.2f}"


@function_tool
async def update_cart_quantity(
    ctx: RunContext[Userdata],
    item_id: Annotated[str, Field(description="Catalog item id to update")],
    quantity: Annotated[int, Field(description="New quantity")],
) -> str:
    if quantity < 1:
        return await remove_from_cart(ctx, item_id)
    for ci in ctx.userdata.cart:
        if ci.item_id.lower() == item_id.lower():
            ci.quantity = quantity
            total = cart_total(ctx.userdata.cart)
            return f"Updated '{ci.name}' quantity to {ci.quantity}. Cart total: \u20B9{total:.2f}"
    return f"Item '{item_id}' not found in cart."


@function_tool
async def show_cart(ctx: RunContext[Userdata]) -> str:
    if not ctx.userdata.cart:
        return "Your cart is empty."
    lines = []
    for ci in ctx.userdata.cart:
        lines.append(f"- {ci.quantity} x {ci.name} @ \u20B9{ci.unit_price:.2f} each = \u20B9{ci.unit_price * ci.quantity:.2f}")
    total = cart_total(ctx.userdata.cart)
    return "Your cart:\n" + "\n".join(lines) + f"\nTotal: \u20B9{total:.2f}"


@function_tool
async def add_recipe(
    ctx: RunContext[Userdata],
    dish_name: Annotated[str, Field(description="Name of dish, e.g. 'chai', 'maggi', 'dal chawal'")],
) -> str:
    key = dish_name.strip().lower()
    if key not in RECIPE_MAP:
        return f"Sorry, I don't have a recipe for '{dish_name}'. Try 'chai', 'maggi' or 'paneer butter masala'."
    added = []
    for item_id in RECIPE_MAP[key]:
        item = find_catalog_item_by_id_db(item_id)
        if not item:
            continue

        found = False
        for ci in ctx.userdata.cart:
            if ci.item_id.lower() == item_id.lower():
                ci.quantity += 1
                found = True
                break
        if not found:
            ctx.userdata.cart.append(CartItem(item_id=item["id"], name=item["name"], unit_price=float(item["price"]), quantity=1))
        added.append(item["name"])

    total = cart_total(ctx.userdata.cart)
    return f"Added ingredients for '{dish_name}': {', '.join(added)}. Cart total: \u20B9{total:.2f}"


@function_tool
async def ingredients_for(
    ctx: RunContext[Userdata],
    request: Annotated[str, Field(description="Natural language request, e.g. 'ingredients for peanut butter sandwich for two'")],
) -> str:
    """Handle high-level ingredient requests like 'ingredients for peanut butter sandwich' or 'get me pasta for two people'.
    Attempts a map lookup first, then falls back to tag inference.
    """
    text = (request or "").strip()
    servings = _parse_servings_from_text(text)

    # try to extract a dish phrase after common verbs
    m = re.search(r"ingredients? for (.+)", text, re.I)
    if m:
        dish = m.group(1)
    else:
        m2 = re.search(r"(?:make|for making|get me what i need for|i need) (.+)", text, re.I)
        dish = m2.group(1) if m2 else text

    # remove trailing 'for X people' fragments
    dish = re.sub(r"for\s+\w+(?: people| person| persons)?", "", dish, flags=re.I).strip()
    key = dish.lower()

    item_ids = []
    if key in RECIPE_MAP:
        item_ids = RECIPE_MAP[key]
    else:
        item_ids = _infer_items_from_tags(dish)

    if not item_ids:
        return f"Sorry, I couldn't determine ingredients for '{request}'. Try a simpler phrase like 'chai' or 'maggi'."

    added = []
    for iid in item_ids:
        item = find_catalog_item_by_id_db(iid)
        if not item:
            continue
        # add with servings as quantity
        found = False
        for ci in ctx.userdata.cart:
            if ci.item_id.lower() == iid.lower():
                ci.quantity += servings
                found = True
                break
        if not found:
            ctx.userdata.cart.append(CartItem(item_id=item['id'], name=item['name'], unit_price=float(item['price']), quantity=servings))
        added.append(item['name'])

    total = cart_total(ctx.userdata.cart)
    return f"I've added {', '.join(added)} to your cart for '{dish}'. (Servings: {servings}). Cart total: ₹{total:.2f}"


@function_tool
async def place_order(
    ctx: RunContext[Userdata],
    customer_name: Annotated[str, Field(description="Customer name")],
    address: Annotated[str, Field(description="Delivery address")],
) -> str:
    if not ctx.userdata.cart:
        return "Your cart is empty."

    order_id = str(uuid.uuid4())[:8]
    now = datetime.utcnow().isoformat() + "Z"
    total = cart_total(ctx.userdata.cart)

    # 1. Persist to DB
    insert_order_db(order_id=order_id, timestamp=now, total=total, customer_name=customer_name, address=address, status="received", items=ctx.userdata.cart)

    # 2. Clear Cart
    ctx.userdata.cart = []
    ctx.userdata.customer_name = customer_name

    # 3. Trigger Background Simulation (Received -> Shipped -> Out for delivery...)
    try:
        # create a background task on the running event loop
        asyncio.create_task(simulate_delivery_flow(order_id))
    except RuntimeError:
        # If there is no running loop, schedule on a new loop in a background thread
        loop = asyncio.new_event_loop()
        asyncio.get_running_loop() if asyncio.get_event_loop().is_running() else None
        # fire-and-forget: run in background
        asyncio.get_event_loop().call_soon_threadsafe(lambda: asyncio.create_task(simulate_delivery_flow(order_id)))

    return f"Order placed successfully! Order ID: {order_id}. Total: \u20B9{total:.2f}. I have initiated express shipping; the status will update automatically shortly."


@function_tool
async def cancel_order(
    ctx: RunContext[Userdata],
    order_id: Annotated[str, Field(description="Order ID to cancel")],
) -> str:
    o = get_order_db(order_id)
    if not o:
        return f"No order found with id {order_id}."

    status = o.get("status", "")
    if status == "delivered":
        return f"Order {order_id} has already been delivered and cannot be cancelled."

    if status == "cancelled":
        return f"Order {order_id} is already cancelled."

    # Update DB
    update_order_status_db(order_id, "cancelled")
    return f"Order {order_id} has been cancelled successfully."


@function_tool
async def get_order_status(
    ctx: RunContext[Userdata],
    order_id: Annotated[str, Field(description="Order ID to check")],
) -> str:
    o = get_order_db(order_id)
    if not o:
        return f"No order found with id {order_id}."
    return f"Order {order_id} status: {o.get('status', 'unknown')}. Updated at: {o.get('updated_at')}"


@function_tool
async def order_history(
    ctx: RunContext[Userdata],
    customer_name: Annotated[Optional[str], Field(description="Optional customer name to filter", default=None)] = None,
) -> str:
    rows = list_orders_db(limit=5, customer_name=customer_name)
    if not rows:
        return "No orders found."
    lines = []
    for o in rows:
        lines.append(f"- {o['order_id']} | \u20B9{o['total']:.2f} | Status: {o.get('status')}")
    prefix = "Recent Orders"
    if customer_name:
        prefix += f" for {customer_name}"
    return prefix + ":\n" + "\n".join(lines)

# -------------------------
# Agent Definition
# -------------------------
class FoodAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""
            You are 'Robin', a helpful assistant for 'Dr Abhishek Shop', an Indian grocery store.
            Currency is Indian Rupees (₹).
            
            Capabilities:
            1. Catalog: Search for Indian items (Amul milk, Tata salt, Maggi, Basmati rice).
            2. Cart: Add/Remove items, Show cart.
            3. Recipes: Add ingredients for dishes like Chai, Maggi, Paneer Butter Masala.
            4. Orders: Place orders.
            5. Cancellation: You can CANCEL an order if the user asks, provided it's not delivered yet.
            
            When placing an order, mention that express tracking is enabled.
            If user asks "Where is my order?", check status. 
            The status advances automatically (simulated) so encourage them to check back in a few seconds.
            """,
            tools=[find_item, add_to_cart, remove_from_cart, update_cart_quantity, show_cart, add_recipe, place_order, cancel_order, get_order_status, order_history],
        )

# -------------------------
# Entrypoint
# -------------------------
def prewarm(proc: JobProcess):
    # load VAD model and stash on process userdata
    try:
        proc.userdata["vad"] = silero.VAD.load()
    except Exception:
        logger.warning("VAD prewarm failed; continuing without preloaded VAD.")


async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
    logger.info("\n" + "🇮🇳" * 12)
    logger.info("🚀 STARTING DR ABHISHEK SHOP (Indian Context + Auto-Tracking)")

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

    await session.start(
        agent=FoodAgent(),
        room=ctx.room,
        room_input_options=RoomInputOptions(noise_cancellation=noise_cancellation.BVC()),
    )

    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
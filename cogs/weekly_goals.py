import discord
from discord.ext import commands
from database import db
from datetime import datetime

class WeeklyGoals(commands.Cog):
    def __init__(self,bot):
        self.bot = bot
    
    @commands.command(name="set_weekly_goal",aliases=["setweek","swg"])
    async def set_weekly_goal(self,ctx):
        def check(msg):
            return msg.author==ctx.author and msg.channel==ctx.channel
        await ctx.send("What is your weekly goal? (separate multiple goals with commas(,))")

        try:
            msg = await self.bot.wait_for("message",check=check,timeout=60)
            goal_names = [goal.strip() for goal in msg.content.split(",") if goal.strip()]
            
            if not goal_names:
                return await ctx.send("❌ No valid goals entered. Please try again.")
            
            user_id = str(ctx.author.id)
            current_week = datetime.now().strftime("%Y-%W") # e.g., "2025-08" (Year-WeekNumber)

            existing_entry = db.weekly_goals_collection.find_one({"user_id": user_id, "week": current_week})

            if existing_entry:
                # Append new goals to the existing list
                updated_goals = list(set(existing_entry["goals"] + goal_names))
                db.weekly_goals_collection.update_one(
                    {"user_id": user_id, "week": current_week},
                    {"$set": {"goals": updated_goals}}
                )
            else:
                # Create a new weekly goal entry
                db.weekly_goals_collection.insert_one({
                    "user_id": user_id,
                    "week": current_week,
                    "goals": goal_names,
                    "daily_tasks": {}  # This will hold daily progress
                })

            await ctx.send(f"✅ Weekly goals set: {', '.join(goal_names)}")

        except TimeoutError:
            await ctx.send("⏳ You took too long to respond. Please try again.")

async def setup(bot):
    await bot.add_cog(WeeklyGoals(bot))
            

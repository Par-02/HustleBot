import discord
import asyncio
from datetime import datetime
from discord.ext import commands
from database.db import db  # Assuming you have a MongoDB connection

class DailyGoals(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="set_daily_goal")
    async def set_daily_goal(self, ctx, *args):
        """Set daily goals under a weekly goal.
        - Interactive: Just type `!set_daily_goal` and bot will ask.
        - Shortcut: Use `!set_daily_goal <weekly_goal> <daily_task> <percentage>`"""

        user_id = str(ctx.author.id)  # Ensure user_id is a string
        current_week = datetime.now().strftime("%Y-%W")  # Match weekly goal format

        # Fetch the user's weekly goals
        user_data = db.weekly_goals_collection.find_one({"user_id": user_id, "week": current_week})

        if not user_data or "goals" not in user_data:
            await ctx.send("⚠️ You haven't set any weekly goals yet!")
            return

        # **Shortcut Mode**
        if len(args) == 3:
            weekly_goal, daily_task, percentage = args

            try:
                percentage = float(percentage)
                if percentage < 0 or percentage > 100:
                    raise ValueError
            except ValueError:
                await ctx.send("⚠️ Please enter a valid percentage (0-100).")
                return

            if weekly_goal not in user_data["goals"]:
                await ctx.send(f"⚠️ `{weekly_goal}` is not in your weekly goals. Please enter a valid weekly goal.")
                return

            # Update Database
            db.daily_goals.update_one(
                {"user_id": user_id, "weekly_goal": weekly_goal, "week": current_week},
                {"$push": {"tasks": {"task": daily_task, "percentage": percentage}}},
                upsert=True
            )

            await ctx.send(f"✅ **{daily_task}** added under **{weekly_goal}** with {percentage}% contribution.")
            return

        # **Interactive Mode**
        await ctx.send("📌 Which weekly goal does this daily task belong to?")

        def check(m):
            return m.author == ctx.author and m.channel == ctx.channel

        try:
            msg = await self.bot.wait_for("message", check=check, timeout=30)
            weekly_goal = msg.content.strip()

            if weekly_goal not in user_data["goals"]:
                await ctx.send(f"⚠️ `{weekly_goal}` is not in your weekly goals. Please enter a valid weekly goal.")
                return

            await ctx.send(f"✅ You selected **{weekly_goal}**. Now enter your daily task.")

            msg = await self.bot.wait_for("message", check=check, timeout=30)
            daily_task = msg.content.strip()

            await ctx.send(f"✅ Got it! Now, what percentage of **{weekly_goal}** does this task cover?")

            msg = await self.bot.wait_for("message", check=check, timeout=30)
            try:
                percentage = float(msg.content.strip())
                if percentage < 0 or percentage > 100:
                    raise ValueError
            except ValueError:
                await ctx.send("⚠️ Please enter a valid percentage between 0 and 100.")
                return

            # Update Database
            db.daily_goals.update_one(
                {"user_id": user_id, "weekly_goal": weekly_goal, "week": current_week},
                {"$push": {"tasks": {"task": daily_task, "percentage": percentage}}},
                upsert=True
            )

            await ctx.send(f"🎯 **{daily_task}** added under **{weekly_goal}** with {percentage}% contribution.")

        except asyncio.TimeoutError:
            await ctx.send("⌛ Time ran out! Please try setting your daily goal again.")

async def setup(bot):
    await bot.add_cog(DailyGoals(bot))

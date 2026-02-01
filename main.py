import discord
import random
import asyncio
import os
from discord.ext import commands
from dotenv import load_dotenv
import themes

load_dotenv()

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# --- ERROR HANDLING ---
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    raise error

# --- UTILS ---
async def nuke_garbage(messages):
    for msg in messages:
        try: await msg.delete()
        except: pass

async def ask_user(ctx, question):
    embed = discord.Embed(description=question, color=discord.Color.teal())
    bot_msg = await ctx.send(embed=embed)
    try:
        msg = await bot.wait_for('message', timeout=120.0, check=lambda m: m.author == ctx.author and m.channel == ctx.channel)
        content = msg.content
        try: await msg.delete(); await bot_msg.delete()
        except: pass
        return content
    except asyncio.TimeoutError:
        try: await bot_msg.delete()
        except: pass
        return None

def check_existing_role(guild, name):
    if not name: return None
    for role in guild.roles:
        if role.name.lower() == name.lower(): return role
    return None

# --- UI COMPONENTS ---

class HubView(discord.ui.View):
    def __init__(self, ctx): super().__init__(timeout=120); self.ctx = ctx; self.choice = None
    @discord.ui.button(label="Style Users", style=discord.ButtonStyle.primary, emoji="✨")
    async def b1(self, i, b): 
        if i.user != self.ctx.author: return
        self.choice = "STYLE"; self.stop(); await i.response.defer()
    @discord.ui.button(label="Nuke Roles", style=discord.ButtonStyle.danger, emoji="🗑️")
    async def b2(self, i, b): 
        if i.user != self.ctx.author: return
        self.choice = "DELETE"; self.stop(); await i.response.defer()

class UserSelectView(discord.ui.View):
    def __init__(self, ctx): super().__init__(timeout=120); self.ctx = ctx; self.selected_members = []
    @discord.ui.select(cls=discord.ui.UserSelect, placeholder="Select Users (Max 25)...", min_values=1, max_values=25)
    async def cb(self, i, s): 
        if i.user != self.ctx.author: return
        self.selected_members = s.values; self.stop(); await i.response.defer()

class DeleteRoleView(discord.ui.View):
    def __init__(self, ctx): super().__init__(timeout=180); self.ctx = ctx
    @discord.ui.select(cls=discord.ui.RoleSelect, placeholder="Select Role to Delete...", min_values=1, max_values=1)
    async def cb(self, i, s): 
        if i.user != self.ctx.author: return
        role = s.values[0]
        try: await role.delete(reason="CHROMA Cleanup"); await i.response.send_message(f"✅ **{role.name}** deleted.", ephemeral=True)
        except: await i.response.send_message(f"❌ Error deleting **{role.name}**.", ephemeral=True)
    @discord.ui.button(label="Finish", style=discord.ButtonStyle.success, emoji="🏁")
    async def fin(self, i, b): 
        if i.user != self.ctx.author: return
        self.stop()

class ThemeView(discord.ui.View):
    def __init__(self, ctx):
        super().__init__(timeout=60); self.ctx = ctx; self.selected_theme = None
        options = [discord.SelectOption(label="Custom Loop (Manual)", value="custom", emoji="🛠️")]
        for l, v in themes.get_themes_list(): options.append(discord.SelectOption(label=l, value=v, emoji="🎨"))
        s = discord.ui.Select(placeholder="Select Theme...", min_values=1, max_values=1, options=options)
        async def cb(i): 
            if i.user != self.ctx.author: return
            self.selected_theme = s.values[0]; self.stop(); await i.response.defer()
        s.callback = cb; self.add_item(s)

class OperationView(discord.ui.View):
    def __init__(self, ctx): super().__init__(timeout=60); self.ctx = ctx; self.mode = None
    @discord.ui.button(label="Full Makeover", style=discord.ButtonStyle.primary, emoji="✨")
    async def m1(self, i, b): 
        if i.user != self.ctx.author: return
        self.mode = "1"; self.stop(); await i.response.defer()
    @discord.ui.button(label="Role Only", style=discord.ButtonStyle.secondary, emoji="👔")
    async def m2(self, i, b): 
        if i.user != self.ctx.author: return
        self.mode = "2"; self.stop(); await i.response.defer()
    @discord.ui.button(label="Nick Only", style=discord.ButtonStyle.secondary, emoji="🪪")
    async def m3(self, i, b): 
        if i.user != self.ctx.author: return
        self.mode = "3"; self.stop(); await i.response.defer()
    @discord.ui.button(label="Assign Existing", style=discord.ButtonStyle.success, emoji="✅")
    async def m4(self, i, b): 
        if i.user != self.ctx.author: return
        self.mode = "4"; self.stop(); await i.response.defer()

class SingleRoleSelectView(discord.ui.View):
    def __init__(self, ctx): super().__init__(timeout=60); self.ctx = ctx; self.role = None
    @discord.ui.select(cls=discord.ui.RoleSelect, placeholder="Select Existing Role...", max_values=1)
    async def cb(self, i, s): 
        if i.user != self.ctx.author: return
        self.role = s.values[0]; self.stop(); await i.response.defer()

# --- CORE LOGIC ---

@bot.event
async def on_ready():
    print(f"🧬 CHROMA SYSTEM ONLINE | Logged as {bot.user}")
    activity = discord.Activity(type=discord.ActivityType.listening, name="!style")
    await bot.change_presence(status=discord.Status.online, activity=activity)

@bot.command()
async def style(ctx):
    await ctx.message.delete()
    garbage = [] 

    # 1. Hub
    hub = HubView(ctx)
    msg = await ctx.send("🎛️ **CHROMA CONTROL:**", view=hub)
    garbage.append(msg)
    await hub.wait()
    
    if not hub.choice: await nuke_garbage(garbage); return

    # 2. Delete Mode
    if hub.choice == "DELETE":
        d_view = DeleteRoleView(ctx)
        d_msg = await ctx.send("🗑️ **Nuke Mode** (Select to delete -> Click Finish)", view=d_view)
        garbage.append(d_msg)
        await d_view.wait()
        await nuke_garbage(garbage)
        end = await ctx.send("✅ **Cleanup Complete.**")
        await asyncio.sleep(5); await end.delete()
        return

    # 3. Style Mode
    elif hub.choice == "STYLE":
        u_view = UserSelectView(ctx)
        u_msg = await ctx.send("👥 **Select Targets:**", view=u_view)
        garbage.append(u_msg)
        await u_view.wait()

        targets = u_view.selected_members
        if not targets: await nuke_garbage(garbage); return

        op_view = OperationView(ctx)
        op_msg = await ctx.send("🛠️ **Select Procedure:**", view=op_view)
        garbage.append(op_msg)
        await op_view.wait()
        if not op_view.mode: await nuke_garbage(garbage); return

        apply_role = op_view.mode in ["1", "2", "4"]
        apply_nick = op_view.mode in ["1", "3"]
        existing_role_mode = (op_view.mode == "4")
        
        fixed_existing_role = None
        if existing_role_mode:
            sr_view = SingleRoleSelectView(ctx)
            sr_msg = await ctx.send("✅ **Select Role to Assign:**", view=sr_view)
            garbage.append(sr_msg)
            await sr_view.wait()
            if sr_view.role: fixed_existing_role = sr_view.role
            else: await nuke_garbage(garbage); return

        theme_data = None
        is_custom_mode = False
        
        if not existing_role_mode:
            t_view = ThemeView(ctx)
            t_msg = await ctx.send("🎨 **Select Vibe:**", view=t_view)
            garbage.append(t_msg)
            await t_view.wait()
            if not t_view.selected_theme: await nuke_garbage(garbage); return
            
            if t_view.selected_theme == "custom": is_custom_mode = True
            else: theme_data = themes.db[t_view.selected_theme]

        processing_msg = await ctx.send("⏳ **Processing Requests...**")
        success_count = 0
        
        for member in targets:
            final_role = None
            nick_to_apply = None

            # Role Logic
            if apply_role:
                if existing_role_mode:
                    final_role = fixed_existing_role
                else:
                    role_name = ""
                    role_color = discord.Color.default()
                    
                    if is_custom_mode:
                        role_name = await ask_user(ctx, f"🏷️ **Role Name for {member.name}?**")
                        if role_name:
                            existing = check_existing_role(ctx.guild, role_name)
                            if existing:
                                final_role = existing
                            else:
                                hex_c = await ask_user(ctx, f"🌈 **Hex Color for {role_name}?** (Ex: #000 or `!random`)")
                                if hex_c:
                                    clean_hex = hex_c.strip().lower()
                                    if clean_hex == "!random": role_color = discord.Color.random()
                                    else:
                                        try: role_color = discord.Color(int(clean_hex.replace("#",""), 16))
                                        except ValueError: role_color = discord.Color.random()
                                else:
                                    role_color = discord.Color.random()
                                final_role = await ctx.guild.create_role(name=role_name, color=role_color, hoist=True)
                    else:
                        role_name = random.choice(theme_data["roles"])
                        role_color = discord.Color(random.choice(theme_data["colors"]))
                        if role_name:
                            existing = check_existing_role(ctx.guild, role_name)
                            final_role = existing if existing else await ctx.guild.create_role(name=role_name, color=role_color, hoist=True)

            # Nick Logic
            if apply_nick:
                template = ""
                if is_custom_mode:
                    template = await ask_user(ctx, f"🪪 **Nick for {member.name}?** (`{{user}}` keeps original)")
                else:
                    template = random.choice(theme_data["nicks"])
                
                if template:
                    if "{user}" in template: nick_to_apply = template.replace("{user}", member.name)
                    else: nick_to_apply = template

            # Application
            try:
                if final_role: await member.add_roles(final_role)
                if nick_to_apply and member.id != ctx.guild.owner_id: await member.edit(nick=nick_to_apply[:32])
                success_count += 1
            except: pass
            await asyncio.sleep(0.5)

        await processing_msg.delete()
        await nuke_garbage(garbage)

        final_msg = await ctx.send(embed=discord.Embed(description=f"✅ **Operation Complete.**\nTargets affected: {success_count}", color=discord.Color.green()))
        await asyncio.sleep(10); await final_msg.delete()

bot.run(os.getenv("DISCORD_TOKEN"))
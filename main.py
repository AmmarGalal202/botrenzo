import discord

from discord.ext import commands, tasks

from flask import Flask
from threading import Thread
import random
import feedparser
import asyncio
from itertools import cycle

app = Flask('')

@app.route('/')
def home():
    return "البوت شغال يا باشا!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# تشغيل الـ Keep Alive
keep_alive()


intents = discord.Intents.default()

intents.message_content = True

intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
@commands.has_permissions(manage_messages=True) # للتأكد أن الشخص لديه صلاحية مسح الرسائل
async def clear(ctx, amount: int = 10):
    """أمر لمسح الرسائل - افتراضياً يمسح 10 رسائل"""
    # مسح الرسالة التي كتبها العضو + عدد الرسائل المطلوبة
    await ctx.channel.purge(limit=amount + 1)
    
    # رسالة تأكيد مؤقتة
    msg = await ctx.send(f"✅ تم مسح {amount} رسالة بنجاح.")
    
    # حذف رسالة التأكيد بعد 3 ثواني
    import asyncio
    await asyncio.sleep(3)
    await msg.delete()

# في حالة عدم وجود صلاحيات تظهر رسالة خطأ
@clear.error
async def clear_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ ليس لديك صلاحية مسح الرسائل (تحتاج صلاحية Manage Messages).")


# IDs الرتب والقنوات

OWNER_ID = 1162192770614702150

STAFF_ID = 1382949604483530752

ADMIN_ID = 1267211069458485439

ADMIN_ROLES = [OWNER_ID, STAFF_ID, ADMIN_ID]

NEWS_CHANNEL_ID = 1525927420333523166

AZKAR_CHANNEL_ID = 1382849929868742696

AD3IA_CHANNEL_ID = 1382865128499712151



from itertools import cycle



# --- الأذكار والأدعية (الـ 50) ---

AZKAR_LIST = [

    "سُبْحَانَ اللهِ وَبِحَمْدِهِ", "أستغفر الله العظيم", "لا إله إلا الله وحده لا شريك له", 

    "اللهم صل وسلم على نبينا محمد", "سبحان الله وبحمده سبحان الله العظيم", "يا حي يا قيوم برحمتك أستغيث",

    "لا حول ولا قوة إلا بالله", "حسبي الله لا إله إلا هو عليه توكلت وهو رب العرش العظيم", 

    "أعوذ بكلمات الله التامات من شر ما خلق", "بسم الله الذي لا يضر مع اسمه شيء في الأرض ولا في السماء وهو السميع العليم",

    "اللهم إني أسألك علماً نافعاً ورزقاً طيباً وعملاً متقبلاً", "اللهم أعني على ذكرك وشكرك وحسن عبادتك",

    "سبحانك اللهم وبحمدك أشهد أن لا إله إلا أنت أستغفرك وأتوب إليك", "اللهم اجعل في قلبي نوراً",

    "يا مقلب القلوب ثبت قلبي على دينك", "اللهم اغفر لي ولوالدي", "الحمد لله حمداً كثيراً طيباً مباركاً فيه",

    "الله أكبر كبيراً والحمد لله كثيراً وسبحان الله بكرة وأصيلاً", "لا إله إلا أنت سبحانك إني كنت من الظالمين",

    "اللهم إني أعوذ بك من العجز والكسل", "اللهم إني أعوذ بك من الهم والحزن", "اللهم إني أعوذ بك من الجبن والبخل",

    "اللهم إني أعوذ بك من غلبة الدين وقهر الرجال", "اللهم إني أسألك الجنة وما قرب إليها من قول أو عمل",

    "اللهم إني أعوذ بك من النار وما قرب إليها من قول أو عمل", "يا رب لك الحمد كما ينبغي لجلال وجهك وعظيم سلطانك",

    "اللهم إني أسألك من خير ما سألك عبدك ونبيك", "اللهم إني أعوذ بك من شر ما استعاذ بك منه عبدك ونبيك",

    "يا رب افتح لي أبواب رحمتك", "يا رب وفقني لما تحب وترضى", "اللهم طهر قلبي من النفاق",

    "اللهم إني أسألك الهدى والتقى والعفاف والغنى", "يا رب اجعلني مقيم الصلاة ومن ذريتي",

    "اللهم إني أسألك العفو والعافية في ديني ودنياي وأهلي ومالي", "اللهم استر عوراتي وآمن روعاتي",

    "اللهم احفظني من بين يدي ومن خلفي", "اللهم أعز الإسلام والمسلمين", "يا رب ارحم موتانا وموتى المسلمين",

    "اللهم إني أسألك الفردوس الأعلى من الجنة", "يا رب اجعل عملي خالصاً لوجهك الكريم",

    "اللهم إني أعوذ بك من فتنة المحيا والممات", "يا رب اشرح لي صدري ويسر لي أمري",

    "اللهم إني أسألك خير هذا اليوم وخير ما بعده", "اللهم إني أعوذ بك من شر هذا اليوم وشر ما بعده",

    "اللهم إني أعوذ بك من الكسل وسوء الكبر", "يا رب لا تكلني إلى نفسي طرفة عين",

    "اللهم إني أسألك الرضا بعد القضاء", "يا رب اجعلني من التوابين واجعلني من المتطهرين",

    "اللهم إنك عفو تحب العفو فاعف عني", "يا رب بلغني ليلة القدر"

]



AD3IA_LIST = [

    "اللهم إنك عفو كريم تحب العفو فاعف عنا", "اللهم إني أعوذ بك من شر ما عملت ومن شر ما لم أعمل",

    "ربنا آتنا في الدنيا حسنة وفي الآخرة حسنة وقنا عذاب النار", "اللهم اغفر لي خطيئتي وجهلي وإسرافي في أمري",

    "اللهم إني أسألك الهدى والتقى والعفاف والغنى", "اللهم إني أعوذ بك من زوال نعمتك وتحول عافيتك",

    "اللهم ارزقني حبك وحب من يحبك", "يا رب اجعلني من عبادك الصالحين", "اللهم إني أسألك علماً نافعاً",

    "اللهم إني أعوذ بك من علم لا ينفع ومن قلب لا يخشع", "اللهم إني أسألك من فضلك ورحمتك",

    "اللهم إني أعوذ بك من الفقر والقلة والذلة", "يا رب اهدني وسددني", "اللهم إني أسألك الثبات في الأمر",

    "اللهم إني أسألك عزيمة الرشد", "يا رب ارزقني من حيث لا أحتسب", "اللهم إني أسألك نفساً مطمئنة",

    "اللهم إني أعوذ بك من شر نفسي", "اللهم إني أسألك جوامع الخير", "اللهم إني أعوذ بك من جوامع الشر",

    "يا رب ارزقني بالزوجة الصالحة", "اللهم اجعلني مباركاً أينما كنت", "اللهم إني أسألك التوفيق في كل أمري",

    "يا رب يسر لي أمري واحلل عقدة من لساني", "اللهم إني أسألك خير المسألة وخير الدعاء",

    "اللهم إني أعوذ بك من فتنة القبر", "يا رب نور لي بصيرتي", "اللهم إني أسألك عيشة هنية وميتة سوية",

    "اللهم ارزقني الصبر على البلاء", "يا رب اجعلني من الشاكرين", "اللهم إني أعوذ بك من قسوة القلب",

    "اللهم إني أسألك بصيره في دينك", "يا رب احفظني بحفظك", "اللهم إني أسألك العافية في جسدي",

    "اللهم إني أعوذ بك من العجز والكسل", "يا رب لا تضلني بعد إذ هديتني", "اللهم إني أسألك مغفرة من عندك",

    "اللهم اجعلني من الذاكرين الشاكرين", "يا رب اغفر لي ذنبي كله", "اللهم إني أعوذ بك من شر الشيطان وشركه",

    "اللهم إني أسألك الراحة في الدنيا والآخرة", "يا رب اجعلني من ورثة جنة النعيم",

    "اللهم إني أعوذ بك من الفتن ما ظهر منها وما بطن", "يا رب اجعل حياتي عامرة بطاعتك",

    "اللهم إني أسألك الفوز بالجنة والنجاة من النار", "يا رب ارفع قدري عندك", "اللهم ارزقني الإخلاص في القول والعمل",

    "اللهم إني أسألك التوبة قبل الموت", "اللهم إني أسألك الشهادة عند الممات"

]



azkar_cycle = cycle(AZKAR_LIST)

ad3ia_cycle = cycle(AD3IA_LIST)



@tasks.loop(hours=24)

async def send_religious_content():

    azkar_chan = bot.get_channel(AZKAR_CHANNEL_ID)

    ad3ia_chan = bot.get_channel(AD3IA_CHANNEL_ID)

    if azkar_chan:

        embed = discord.Embed(description=f"**{next(azkar_cycle)}**", color=discord.Color.dark_grey())

        embed.set_author(name="تحفة الأذكار", icon_url=bot.user.display_avatar.url)

        await azkar_chan.send(embed=embed)

    if ad3ia_chan:

        embed = discord.Embed(description=f"**{next(ad3ia_cycle)}**", color=discord.Color.blue())

        embed.set_author(name="تحفة الأدعية", icon_url=bot.user.display_avatar.url)

        await ad3ia_chan.send(embed=embed)

class GameButton(discord.ui.Button):
    def __init__(self, role_id, label, emoji_url, custom_id):
        super().__init__(label=label, style=discord.ButtonStyle.secondary, emoji=discord.PartialEmoji.from_str(f"<:custom:{emoji_url}>"), custom_id=custom_id)
        self.role_id = role_id
    async def callback(self, i: discord.Interaction):
        role = i.guild.get_role(self.role_id)
        if role in i.user.roles: await i.user.remove_roles(role); await i.response.send_message("تمت الإزالة", ephemeral=True)
        else: await i.user.add_roles(role); await i.response.send_message("تمت الإضافة", ephemeral=True)

# --- نظام الاقتراحات ---

class SuggestionModal(discord.ui.Modal, title='اقتراح لعبة'):

    game_name = discord.ui.TextInput(label='اسم اللعبة', placeholder='اكتب اسم اللعبة هنا...')

    desc = discord.ui.TextInput(label='وصف اللعبة', style=discord.TextStyle.paragraph, placeholder='اكتب وصف اللعبة هنا...')

    

    async def on_submit(self, i: discord.Interaction):

        # تنسيق الخط بالعريض **...**

        embed = discord.Embed(title="💡 **اقتراح لعبة جديد**", color=discord.Color.gold())

        embed.add_field(name="**اسم اللعبة:**", value=f"**{self.game_name.value}**", inline=False)

        embed.add_field(name="**الوصف:**", value=f"**{self.desc.value}**", inline=False)

        embed.set_footer(text=f"مقترح من: {i.user.name}")

        

        # إرسال الرسالة

        msg = await i.channel.send(embed=embed)

        

        # إضافة الريأكشن تلقائياً

        await msg.add_reaction("✅")

        await msg.add_reaction("❌")

        

        await i.response.send_message("تم إرسال اقتراحك بنجاح!", ephemeral=True)

class GamesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(GameButton(1382736826066014258, "PUBG", "1382932771411988520", "role_pubg"))
        self.add_item(GameButton(1382736823968858234, "Mta", "1382932758317367326", "role_mta"))
        self.add_item(GameButton(1382736825033949195, "Fortnite", "1382932782870953986", "role_fortnite"))
        self.add_item(GameButton(1382736824589357086, "Roblox", "1382932852001476618", "role_roblox"))
        self.add_item(GameButton(1382933645672845453, "Valorant", "1382934848410353715", "role_val"))
        self.add_item(GameButton(1382736821254881341, "Minecraft", "1382932777795588136", "role_mine"))
        self.add_item(GameButton(1382736809792114790, "Rocket League", "1382932764642246747", "role_rocket"))
        self.add_item(GameButton(1382949301415579648, "efootball 2026", "1525874847606116432", "role_efoot"))
        self.add_item(GameButton(1382933646465437747, "Fc 26", "1525874374119391384", "role_fc"))
        self.add_item(GameButton(1382949318763483216, "Fivem", "1382948565474869329", "role_fivem"))
        self.add_item(GameButton(1382933647228928000, "Gta V", "1382948577004879922", "role_gta"))
        self.add_item(GameButton(1382949296856502376, "Blood Strike", "1382948562165301258", "role_blood"))

class SuggestionView(discord.ui.View):

    def __init__(self): super().__init__(timeout=None)

    @discord.ui.button(label="اقترح", style=discord.ButtonStyle.primary, custom_id="suggest_btn")

    async def suggest(self, i: discord.Interaction, b: discord.ui.Button):

        await i.response.send_modal(SuggestionModal())



# --- الأمر الخاص بإرسال رسالة الاقتراح ---

@bot.command()

async def setup_suggestion(ctx):

    await ctx.send("### **اضغط هنا لاقتراح الالعاب**", view=SuggestionView())



# --- كود التيكتات الخاص بك ---

class RenameModal(discord.ui.Modal, title='تغيير اسم التذكرة'):

    new_name = discord.ui.TextInput(label='الاسم الجديد')

    async def on_submit(self, i: discord.Interaction):

        await i.channel.edit(name=self.new_name.value)

        await i.response.send_message(f"تم تغيير الاسم!", ephemeral=True)



class UserSelectView(discord.ui.View):

    def __init__(self, mode, channel):

        super().__init__()

        self.mode, self.channel = mode, channel

        self.select = discord.ui.UserSelect(placeholder="اختر عضواً...")

        self.select.callback = self.user_callback

        self.add_item(self.select)

    async def user_callback(self, i: discord.Interaction):

        user = self.select.values[0]

        if self.mode == "add": await self.channel.set_permissions(user, read_messages=True, send_messages=True)

        else: await self.channel.set_permissions(user, overwrite=None)

        await i.response.send_message(f"تم تنفيذ العملية.", ephemeral=True)



class TicketInnerView(discord.ui.View):

    def __init__(self, creator):

        super().__init__(timeout=None)

        self.creator = creator

    @discord.ui.select(placeholder="قائمة الإدارة...", custom_id="inner_menu_final_v4", options=[

        discord.SelectOption(label="استدعاء صاحب التذكرة", value="come", emoji="👤"),

        discord.SelectOption(label="تغيير الاسم", value="rename", emoji="📝"),

        discord.SelectOption(label="إضافة عضو", value="add", emoji="➕"),

        discord.SelectOption(label="إزالة عضو", value="remove", emoji="➖"),

        discord.SelectOption(label="Reset Menu", value="reset", emoji="🔄")

    ])

    async def select_callback(self, i: discord.Interaction, select: discord.ui.Select):

        if not any(r.id in ADMIN_ROLES for r in i.user.roles): return await i.response.send_message("للإدارة فقط!", ephemeral=True)

        if select.values[0] == "come": await i.channel.send(f"{self.creator.mention}، الإدارة تطلب حضورك!")

        elif select.values[0] == "rename": await i.response.send_modal(RenameModal())

        elif select.values[0] == "add": await i.response.send_message(view=UserSelectView("add", i.channel), ephemeral=True)

        elif select.values[0] == "remove": await i.response.send_message(view=UserSelectView("remove", i.channel), ephemeral=True)

        elif select.values[0] == "reset": await i.message.edit(view=TicketInnerView(self.creator))




class TicketActionView(discord.ui.View):

    def __init__(self):

        super().__init__(timeout=None)

        self.claimed_by = None

    @discord.ui.button(label="استلام", style=discord.ButtonStyle.green, custom_id="claim_final_v4")

    async def claim(self, i: discord.Interaction, b: discord.ui.Button):

        if not any(r.id in ADMIN_ROLES for r in i.user.roles): return await i.response.send_message("للإدارة فقط!", ephemeral=True)

        self.claimed_by = i.user

        await i.response.send_message(f"تم استلام التذكرة من قبل {i.user.mention}")

    @discord.ui.button(label="نقل التذكرة", style=discord.ButtonStyle.blurple, custom_id="move_final_v4")

    async def move(self, i: discord.Interaction, b: discord.ui.Button):

        if not any(r.id in ADMIN_ROLES for r in i.user.roles): return await i.response.send_message("للإدارة فقط!", ephemeral=True)

        await i.response.send_message("اختر القسم الجديد:", view=MainTicketView(), ephemeral=True)

    @discord.ui.button(label="استدعاء الإداري", style=discord.ButtonStyle.gray, custom_id="call_final_v4")

    async def call(self, i: discord.Interaction, b: discord.ui.Button):

        if self.claimed_by: await i.response.send_message(f"{self.claimed_by.mention}، صاحب التذكرة يناديك.")

        else: await i.response.send_message("لم يستلمها إداري بعد.", ephemeral=True)

    @discord.ui.button(label="إغلاق", style=discord.ButtonStyle.red, custom_id="close_final_v4")

    async def close(self, i: discord.Interaction, b: discord.ui.Button):

        if any(r.id in ADMIN_ROLES for r in i.user.roles): await i.channel.delete()



class MainTicketView(discord.ui.View):

    def __init__(self): super().__init__(timeout=None)

    @discord.ui.select(placeholder="اختر نوع التذكرة...", custom_id="main_menu_final_v4", options=[

        discord.SelectOption(label="دعم فني", value="Support", emoji="💻"),

        discord.SelectOption(label="طلب إعلان", value="Ad", emoji="📢"),

        discord.SelectOption(label="تقديم إدارة", value="Apply", emoji="🛡️"),

        discord.SelectOption(label="اقتراحات فيديو", value="Video", emoji="💡")

    ])

    async def select_callback(self, i: discord.Interaction, select: discord.ui.Select):

        # 1. أول حاجة هنعملها هي تحديث الرسالة فوراً عشان علامة الصح تختفي

        await i.response.edit_message(view=MainTicketView())

        

        # 2. كمل باقي الكود بتاع فتح التيكت عادي جداً

        try:

            guild = i.guild

            overwrites = {guild.default_role: discord.PermissionOverwrite(read_messages=False), i.user: discord.PermissionOverwrite(read_messages=True, send_messages=True)}

            for rid in ADMIN_ROLES:

                role = guild.get_role(rid)

                if role: overwrites[role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)

            

            channel = await guild.create_text_channel(f"ticket-{select.values[0]}", overwrites=overwrites)

            embed = discord.Embed(title=f"تذكرة {select.values[0]}", description=f"أهلاً {i.user.mention}\nيرجى انتظار رد الإدارة.", color=discord.Color.blue())

            embed.set_thumbnail(url=guild.icon.url)

            await channel.send(embed=embed, view=TicketActionView())

            await channel.send(view=TicketInnerView(i.user))

            

            # 3. نبعت رسالة خاصة للعضو إنه التيكت اتفتحت

            await i.followup.send(f"تم فتح التذكرة: {channel.mention}", ephemeral=True)

            

        except Exception as e: print(e)



@bot.event

async def setup_hook():

    bot.add_view(MainTicketView())

    bot.add_view(TicketActionView())

    bot.add_view(TicketInnerView(None))

    bot.add_view(SuggestionView())

      # ضيف السطر ده بس:
    bot.add_view(GamesView()) 
    
    send_religious_content.start()

    



@bot.command()

async def setup_ticket(ctx):

    embed = discord.Embed(title="𝐓𝐢𝐜𝐤𝐞𝐭 - تـيـكـت", description="اختر نوع التذكرة لإنشاء تذكرة")

    embed.set_thumbnail(url=ctx.guild.icon.url)

    await ctx.send(embed=embed, view=MainTicketView())


@bot.command()
@commands.has_permissions(administrator=True)
async def setup_roles(ctx):
    # ممكن تخليها Embed بدل ما هي رسالة عادية
    embed = discord.Embed(title="🎮 اختر ألعابك", description="اضغط على الأزرار أدناه للحصول على رتبة اللعبة:", color=discord.Color.gold())
    await ctx.send(embed=embed, view=GamesView())

@bot.command()

async def send_rules(ctx):

    rules = [

        "**1. احترام الجميع وعدم السب.**",

        "**2. ممنوع الإعلانات داخل السيرفر.**",

        "**3. ممنوع ذكر الأهل في الحديث.**",

        "**4. ممنوع الحديث والعنصرية في الدين.**",

        "**5. ممنوع يكون اسمك / صورتك الشخصية تمثل العنصرية أو تلميح لأي كلام غير لائق.**",

        "**6. ممنوع أي نوع من المحتوى الإباحي.**",

        "**7. السبام ممنوع.**",

        "**8. يجب على الجميع الالتزام بالقوانين لتجنب الطرد أو الكتم أو الباند من السيرفر.**"

    ]

    

    # تنسيق القوانين كرسالة واحدة كبيرة وواضحة

    full_text = "\n\n".join(rules)

    

    embed = discord.Embed(

        title="📜 قوانين Renzo", 

        description=full_text, 

        color=discord.Color.red()

    )

    embed.set_thumbnail(url=ctx.guild.icon.url)

    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(administrator=True)
async def news(ctx, *, content):
    news_channel = bot.get_channel(NEWS_CHANNEL_ID)
    
    if news_channel:
        # إرسال الخبر فقط بدون تأكيد
        await news_channel.send(f"@everyone\n\n{content}", allowed_mentions=discord.AllowedMentions(everyone=True))
        
        # اختياري: لو عايز البوت يمسح أمرك اللي كتبته عشان الروم تفضل نظيفة
        try:
            await ctx.message.delete()
        except:
            pass
    else:
        await ctx.send("❌ قناة الأخبار غير موجودة!")

# تأكد من إضافة معالجة خطأ لو الشخص مش أدمن
@news.error
async def news_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ هذا الأمر للإداريين فقط.")

@bot.event
async def on_message(message):
    # نتأكد إن الرسالة في روم اليوتيوب وإن اللي باعت مش البوت نفسه عشان ميعلقش
    if message.channel.id == 1525918304814764092 and message.author != bot.user:
        # نستنى ثانية واحدة (اختياري) عشان الرسالة تبان إنها رد
        import asyncio
        await asyncio.sleep(1)
        
        # نبعت الـ GIF
        GIF_SEPARATOR_URL = "https://images-ext-1.discordapp.net/external/9jtBhi1SG2wHb-JJ2Q1bgnsv5EgoPFnQIy4rWyNmtoc/https/i.postimg.cc/hP57PNzt/standard.gif"
        await message.channel.send(GIF_SEPARATOR_URL)

    # السطر ده ضروري جداً عشان أوامر البوت (!news, !clear إلخ) تفضل شغالة
    await bot.process_commands(message)

bot.run('MTUxNzQwODI1ODMwNDkwMTE0MA.G2IIL7.weyxuHzeR2R41bi_Ythdn3NSlJX2zMhcUH1hlY') 


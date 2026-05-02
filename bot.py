import discord
from discord.ext import commands
import requests
import ipaddress

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ {bot.user} is online!')

def is_valid_ip(ip):
    try:
        ipaddress.ip_address(ip.strip())
        return True
    except:
        return False

@bot.command()
async def iplookup(ctx, ip_address: str = None):
    if not ip_address:
        await ctx.send("**Usage:** `!iplookup 8.8.8.8`\nExample: `!iplookup 1.1.1.1`")
        return
    
    ip_address = ip_address.strip()
    if not is_valid_ip(ip_address):
        await ctx.send("❌ Invalid IP address!")
        return

    async with ctx.typing():
        try:
            r = requests.get(f"http://ip-api.com/json/{ip_address}", timeout=10)
            data = r.json()
            
            if data.get('status') == 'fail':
                await ctx.send("❌ Could not find information for this IP.")
                return
                
            embed = discord.Embed(title=f"🌍 IP Lookup: {ip_address}", color=0x00ff00)
            embed.add_field(name="Location", value=f"{data.get('city')}, {data.get('regionName')}, {data.get('country')}", inline=False)
            embed.add_field(name="ISP", value=data.get('isp', 'N/A'), inline=True)
            embed.add_field(name="Organization", value=data.get('org', 'N/A'), inline=True)
            embed.add_field(name="Timezone", value=data.get('timezone', 'N/A'), inline=True)
            
            lat = data.get('lat')
            lon = data.get('lon')
            if lat and lon:
                embed.add_field(name="Map", value=f"[Google Maps](https://www.google.com/maps?q={lat},{lon})", inline=False)
            
            await ctx.send(embed=embed)
        except:
            await ctx.send("⚠️ Error connecting to lookup service. Try again later.")

bot.run("MTUwMDE0OTQzNzEwMjU1NTI1Nw.G0MHNz.cHgGJMo0HzglQ-W3zLuXtCEyoAtP_GREVuvvv0")

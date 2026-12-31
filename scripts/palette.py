"""The story's colours, all in this one file. Edit it for every new story: take the colours from the real place of the story.
HERO = the one strong colour, only on the hero and his things. RIVAL = the other side, quieter. Everything else stays calm."""
HERO,RIVAL='#E9B23C','#5B7C9E'          # example story: small parts of brass in a world of night, steel and graphite
INK,PAPER,CREAM='#121923','#F4F1EA','#E9E4D8'
# stages: back wall, floor, light, light power, sky fill. The names stay (peach teal ice lemon lav mint rose blue), the colours are yours
STAGE=dict(peach=('#4A4640','#5B554C','#FFE9CC',1.35,.62),teal=('#1B2733','#263441','#FFEFD9',1.7,.60),ice=('#AEB9C2','#C6CED4','#F7FAFF',1.10,.80),lemon=('#8E8672','#A49B85','#FFF1D8',1.20,.70),
 lav=('#3A4552','#4A5764','#F3F6FF',1.45,.65),mint=('#3F4B45','#525F57','#FFF6E6',1.40,.62),rose=('#6B5B52','#7E6D62','#FFEBD6',1.25,.65),blue=('#22303F','#2F4051','#EAF2FF',1.55,.62))
CLOTH=dict(red='#8E3B34',navy='#22344E',green='#46614F',teal='#3C5A60',yellow='#C9A24A',purple='#5A5062',pink='#B79488',grey='#87919A',cloth='#E4DFD3')
WOOD='#7F5D3C'
def rgb(c,k=1.): c=c.lstrip('#'); return tuple((int(c[i:i+2],16)/255)**2.2*k for i in (0,2,4))   # for rings, trails and glows

"""The story's colours, all in this one file. Edit it for every new story: take the colours from the real place of the story.
HERO = the one strong colour, only on the hero and his things. RIVAL = the other side, quieter. Everything else stays calm.
VIBRANT RULE (owner, 2027-01-01): saturated living colours always — teal/blue skies, saturated
land, warm light. No dominant dull brown/grey/olive anywhere; wood only light+saturated and small."""
HERO,RIVAL='#FFB52E','#2E7FC2'          # solar gold hero on saturated sea-blue rival (reference style)
INK,PAPER,CREAM='#0B1626','#FFF6E0','#FFE9B8'
# stages: back wall, floor, light, light power, sky fill. The names stay (peach teal ice lemon lav mint rose blue), the colours are yours
STAGE=dict(peach=('#14507A','#1B6CA8','#FFE9CC',1.5,.66),teal=('#0E4A6E','#17648F','#FFEFD9',1.85,.64),ice=('#7FB6D9','#A8D2EA','#F7FAFF',1.25,.82),lemon=('#1B6CA8','#2E8BC7','#FFF1D8',1.4,.74),
 lav=('#274E7D','#35648F','#F3F6FF',1.6,.68),mint=('#146B6B','#1E8A7A','#FFF6E6',1.55,.66),rose=('#8A4A2E','#C2703E','#FFEBD6',1.45,.68),blue=('#14507A','#1E6FA8','#EAF2FF',1.7,.66))
CLOTH=dict(red='#D94F30',navy='#1B4F8A',green='#2E8B57',teal='#15919B',yellow='#FFB52E',purple='#6C4AB0',pink='#F28B82',grey='#7FA8C9',cloth='#FFF1D6')
WOOD='#C98A4B'
def rgb(c,k=1.): c=c.lstrip('#'); return tuple((int(c[i:i+2],16)/255)**2.2*k for i in (0,2,4))   # for rings, trails and glows

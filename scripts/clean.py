"""The owner's rule for every written word a viewer sees: no commas, no full stops, no colons, no quotes, no vowel marks. Only spaces, and the shadda.
A decimal point inside a number stays, because removing it changes the number: round the number instead. Thousands are parted by a gap when the number stands alone; beside Arabic letters the number is joined, or its halves would swap places."""
import re
_V=re.compile('[\u064b-\u0650\u0652-\u065f\u0670\u06d6-\u06ed]'); _P=re.compile(r'[،؛؟,;:!?"\'«»“”‘’()\[\]{}…·•|/\\–—_]+')
def clean(s):
    s=str(s).replace('\u0651\u064b','\u0651'); s=_V.sub('',s); s=re.sub(r'(?<=\d)[,٬](?=\d{3})','\u00a0' if not re.search('[\u0621-\u064a]',s) else '',s); s=re.sub(r'(?<=\d)\.(?=\d)','\ue000',s); s=_P.sub(' ',s).replace('.',' '); return re.sub(r' +',' ',s.replace('\ue000','.')).strip(' ')
if __name__=='__main__':
    for q in ('المصدر: QSR Magazine، من إفصاح صب واي','32,737','مئةً وستّةٌ، أو «توضيحي»!','9.6 مليار','محلّ','بســلام','ثم... ماذا؟'): print(repr(q),'->',repr(clean(q)))

# Printed words of this story
chap('ch1',1,'آلات الحليب'); chap('ch2',2,'ألف دولار'); chap('ch3',3,'حول العالم'); chap('ch4',4,'محلان متجاوران'); chap('ch5',5,'الخريطة المظلمة'); chap('ch6',6,'تحت المطعم')
flat('sg_sub',1024,168,'صب واي','#E2AE3A','#1B2226',110)
flat('sg_mc',1024,256,'ماكدونالدز','#9C3A28','#F4F1EA',130)
flat('p_contract',600,800,'عقد','#F4F1EA',INK,150,'الاسم وطريقة العمل')
flat('p_rent',600,800,'إيجار','#F4F1EA',INK,140,'المكان')
flat('p_name',600,800,'الاسم','#F4F1EA',INK,140,'رسوم')
flat('p_law',600,800,'قانون','#F4F1EA',INK,140,'برمودا 1997')
flat('p_letter',800,600,'رسالة مفتوحة','#F4F1EA',INK,96,'أكثر من مئة صاحب محل')
flat('p_reply',800,600,'رد الشركة','#F4F1EA',INK,96,'')
flat('p_bill',512,256,'100','#7F9A7B','#F4F1EA',130)
flat('p_tuition',600,800,'رسوم الجامعة','#F4F1EA',INK,84,'')
flat('p_price',512,320,'خصم','#C2452F','#F4F1EA',150)

from city_signs import SIGNS
for n,(t,b,f) in SIGNS.items(): flat(n,1024,168,t,b,f,96)

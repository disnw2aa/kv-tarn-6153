from engine import *   # noqa  (colours)
import info2
R3 = [('GROSS COMMISSION', 912000), ('STAFF SALARY', -144000), ('EB + GENERATOR', -55000), ('EVAPORATION LOSS', -81000), ('LFR + MAINTENANCE', -65000), ('CARD + SHORTAGES', -30000)]
R4 = [('IN HAND NOW', 537000), ('LEASE RENT', -150000), ('LOAN EMI', -85000)]

HD = {
0: ('₹2.83 CRORE', 'ONE BUNK, ONE MONTH', 's'), 1: ('JUST ₹3 LAKH', 'NET PROFIT LEFT', 'g'), 2: ('WHY SO LOW?', 'THE REAL QUESTION', 'q'),
3: ('OPEN THE BOOKS', 'MEDIUM TAMIL NADU BUNK', 'n'), 4: ('COMMISSION?', 'PER LITRE, REALLY', 'q'), 5: ('HIDDEN COSTS', 'EVEN THE AIR TAKES CASH', 'g'),
6: ('OWN VS RENT', 'PROFIT FLIPS', 'c'), 7: ('WHY EXTRA BUSINESS', 'ATM, OIL, EV', 'n'), 8: ('BONUS RULE', 'SAVE ON FUEL', 'h'),
9: ('WELCOME!', 'VISHAYAM ENNA', 'h'), 10: ('SUBSCRIBE', 'REAL BUSINESS MATH', 'h'), 11: ("LET'S GO", 'INSIDE THE BUNK', 'n'),
12: ('', None, 'n'), 13: ('MORNING QUEUE', 'EVERY BUNK, EVERY DAY', 'n'), 14: ('10 VEHICLES / MIN', 'CAR, BIKE, AUTO, LORRY', 'n'),
15: ('A THOUGHT', 'CROSSES EVERY MIND', 'q'), 16: ('MONEY RAIN?', 'LIFE SETTLED?', 's'), 17: ('THE TRAP', 'LOOK CLOSER', 'g'), 18: ('TOTAL SALES', 'TURNOVER ONLY', 'g'),
19: ('NOT PROFIT', 'TURNOVER ≠ PROFIT', 'g'), 20: ('TEA SHOP TEST', 'SIMPLE EXAMPLE', 'c'), 21: ('ONE TEA', '₹15', 'c'), 22: ('ONE TEA', '₹15', 'c'),
23: ('PRICE FIXED', 'NOT BY OWNER', 'g'), 24: ('NOT THE OWNER', 'PRICE IS FIXED', 'g'), 25: ('GOVT + OIL COS', 'SET THE PRICE', 'g'),
26: ('PETROL ₹108.63', 'COIMBATORE, DEC 2026', 'n'), 27: ('DIESEL ₹100.45', 'PER LITRE', 'n'), 28: ('CASE STUDY', 'MEDIUM HIGHWAY BUNK', 'n'),
29: ("SENTHIL'S BUNK", 'THE OWNER', 'h'), 30: ('5,000 L PETROL', 'EVERY DAY', 'n'), 31: ('4,000 L DIESEL', 'EVERY DAY', 'n'), 32: ('9,000 LITRES', 'PER DAY', 's'),
33: ('30-DAY FUEL', 'PETROL 1,50,000 L', 'n'), 34: ('DIESEL', '1,20,000 L', 'n'), 35: ('2,70,000 L', 'EVERY MONTH', 's'),
36: ('MONEY MATHS', 'TIME TO CALCULATE', 'c'), 37: ('PETROL SALES', '× ₹108.63', 'c'), 38: ('₹1.62 CRORE', 'PETROL SALES', 'c'),
39: ('DIESEL SALES', '× ₹100.45', 'c'), 40: ('₹1.20 CRORE', 'DIESEL SALES', 'c'), 41: ('TOTAL SALES', 'ADD BOTH', 'c'), 42: ('₹2.83 CRORE', 'MONTHLY TURNOVER', 's'),
43: ('A CROREPATI?', 'IT LOOKS THAT WAY', 'q'), 44: ('FIRST TRUTH', 'HERE IT COMES', 'g'), 45: ('97% GOES OUT', 'OIL CO + TAX', 'g'), 46: ('OWNER KEEPS', 'FIXED COMMISSION', 'h'), 47: ('NOT A TRADER', 'A COMMISSION AGENT', 's'),
48: ('', None, 'n'), 49: ('COMMISSION', 'HOW MUCH PER LITRE?', 'q'), 50: ('OFFICIAL DATA', 'PPAC NUMBERS', 'n'), 51: ('LAST REVISED', 'DEC 2024', 'n'), 52: ('NO CHANGE', 'SINCE THEN', 'g'),
53: ('PETROL BASE', '₹3,144 / KILOLITRE', 'c'), 54: ('₹3.14 / LITRE', 'BASE COMMISSION', 'c'), 55: ('PLUS 0.87%', 'OF BILLABLE PRICE', 'c'), 56: ('≈ ₹4 / LITRE', 'PETROL COMMISSION', 's'),
57: ('DIESEL BASE', '₹2,332 / KILOLITRE', 'c'), 58: ('₹2.33 / LITRE', 'BASE COMMISSION', 'c'), 59: ('≈ ₹2.60 / LITRE', 'DIESEL COMMISSION', 's'),
60: ('DEALER DEMAND', 'NOVEMBER 2026', 'n'), 61: ('COSTS ARE UP', 'SALARY, EB, REPAIRS', 'g'), 62: ('RATE STUCK', '2 YEARS', 'g'), 63: ('THE ASK', 'PETROL + DIESEL', 'q'), 64: ('NOT APPROVED', 'YET', 'g'),
65: ('USE OLD RATE', 'ACTIVE COMMISSION', 'n'), 66: ('PETROL', '1,50,000 L × ₹4', 'c'), 67: ('₹6,00,000', 'PETROL COMMISSION', 'c'), 68: ('DIESEL', '1,20,000 L × ₹2.60', 'c'), 69: ('₹3,12,000', 'DIESEL COMMISSION', 'c'),
70: ('GROSS ₹9,12,000', 'ADD BOTH', 's'), 71: ('SHRUNK FAST', '₹2.83 CR → ₹9.12 L', 's'), 72: ('NOT OVER', 'STORY CONTINUES', 'q'), 73: ('NET PROFIT?', 'IS THIS IT?', 'q'), 74: ('NO, GROSS', 'GROSS MARGIN ONLY', 'g'),
75: ('COSTS EXPLODE', 'EVERY MONTH', 'g'), 76: ('NOT FOR HOME', 'IT WILL NOT STAY', 'g'), 77: ('₹108.63 → ₹4', 'OWNER GROSS SHARE', 's'),
78: ('', None, 'n'), 79: ('₹9,12,000', 'ON THE WHITEBOARD', 'c'), 80: ('DEDUCT LIVE', 'ONE BY ONE', 'c'), 81: ('1. STAFF SALARY', 'BIGGEST COST', 'g'), 82: ('1. STAFF SALARY', 'BIGGEST COST', 'g'),
83: ('SHIFT TEAM', 'ATTENDANTS + CASHIER', 'n'), 84: ('9 STAFF', 'AT LEAST', 'c'), 85: ('₹16,000 × 9', '= ₹1,44,000', 'c'), 86: ('LEFT ₹7,68,000', 'AFTER SALARY', 'g'),
87: ('2. POWER BILL', 'EB + GENERATOR', 'g'), 88: ('COMMERCIAL TARIFF', 'EVERYTHING RUNS ON IT', 'n'), 89: ('POWER CUT?', 'GENERATOR DIESEL', 'g'), 90: ('₹55,000', 'EVERY MONTH', 'c'),
91: ('LEFT ₹7,13,000', 'AFTER POWER', 'g'), 92: ('3. SILENT KILLER', 'EVAPORATION LOSS', 'g'), 93: ('EVAPORATION', 'LOSS', 'g'), 94: ('PETROL VANISHES', 'FAST EVAPORATING', 'n'), 95: ('WHERE IT ESCAPES', 'UNLOAD, FILL, HEAT', 'n'),
96: ('LEGAL LIMIT 0.75%', 'HANDLING LOSS', 'n'), 97: ('WE USE 0.5%', 'CONSERVATIVE', 'c'), 98: ('0.5% OF 1,50,000 L', '= 750 LITRES', 'c'), 99: ('750 L × ₹108.63', '', 'c'), 100: ('≈ ₹81,000', 'LOST EVERY MONTH', 's'),
101: ('NO THEFT', 'NO MISTAKE', 'n'), 102: ('JUST AIR', '₹81,000 GONE', 'g'), 103: ('LEFT ₹6,32,000', 'AFTER EVAPORATION', 'g'),
104: ('4. LFR + REPAIRS', 'OIL COMPANY FEES', 'g'), 105: ('LICENCE FEE', 'RECOVERY (LFR)', 'n'), 106: ('+ 18% GST', 'A-SITE / B-SITE', 'n'), 107: ('LFR ≈ ₹35,000', 'WITH GST', 'c'),
108: ('REPAIRS ₹30,000', 'CALIBRATION, AUDIT', 'c'), 109: ('TOTAL ₹65,000', 'FOURTH COST', 'c'), 110: ('LEFT ₹5,67,000', 'AFTER LFR', 'g'),
111: ('5. PAYMENT COSTS', 'CARDS + SHORTAGES', 'g'), 112: ('UPI IS FREE', 'CARDS ARE NOT', 'n'), 113: ('≈ ₹30,000', 'EVERY MONTH', 'c'), 114: ('LEFT ₹5,37,000', 'AFTER ALL 5', 'g'),
115: ('MELTING FAST', 'BEFORE LAND + LOAN', 's'), 116: ('', None, 'n'), 117: ('THE BIG TWIST', 'NOW IT GETS REAL', 's'), 118: ('₹5,37,000', 'IN HAND NOW', 'c'),
119: ('OWN OR LEASE?', 'THE BIG QUESTION', 'q'), 120: ('NO OWN LAND', 'MOST NEW DEALERS', 'g'), 121: ('LEASE RENT', '₹1.5 LAKH / MONTH', 'g'), 122: ('LEFT ₹3,87,000', 'AFTER RENT', 'g'),
123: ('SETUP LOAN', 'WORKING CAPITAL', 'n'), 124: ('₹30-50 LAKH LOAN', 'TANK, CANOPY, STOCK', 'n'), 125: ('EMI ₹85,000', 'EVERY MONTH', 'g'), 126: ('FINAL ₹3,02,000', 'AFTER EMI', 's'),
127: ('NET PROFIT', 'BEFORE TAX', 's'), 128: ('MYTH VS FACT', 'LET US CHECK', 'q'), 129: ('THE MYTH', '₹5 LAKH GUARANTEED', 'g'), 130: ('THE FACT', 'VOLUME DECIDES', 'g'),
131: ('VILLAGE BUNK', '2,000 L + 1,500 L / DAY', 'n'), 132: ('GROSS ₹3,57,000', 'SMALL TOWN BUNK', 'c'), 133: ('AFTER COSTS', '₹80K TO ₹1 LAKH', 'g'),
134: ('OWN LAND OK', 'LEASE MEANS LOSS', 'g'), 135: ('LEASE = LOSS', 'RENT KILLS IT', 'g'), 136: ('VOLUME IS KING', 'LOCATION + VOLUME', 's'),
137: ('', None, 'n'), 138: ('A DOUBT', 'WHY INVEST?', 'q'), 139: ('₹3 LAKH ONLY?', 'THEN WHY CRORES?', 'q'), 140: ('THE SECOND GAME', 'SMART OWNERS PLAY', 'h'),
141: ('FUEL = FIXED', 'REGULATED', 'g'), 142: ('NON-FUEL', 'UNREGULATED PROFIT', 'h'), 143: ('ENGINE OIL', 'LUBRICANT MARGIN', 'h'), 144: ('MARGIN BEATS FUEL', 'MANY TIMES OVER', 'h'),
145: ('ATM + SHOP RENT', 'PASSIVE INCOME', 'h'), 146: ('₹15K - ₹25K', 'PER MONTH', 'h'), 147: ('STORE, TEA, WASH', 'EV CHARGING', 'h'), 148: ('₹60K - ₹1.5L', 'EXTRA EVERY MONTH', 's'),
149: ('ASSET VALUE', 'THE BIGGER GAME', 'h'), 150: ('OWN LAND WINS', 'SAVE ₹1.5L RENT', 'h'), 151: ('LAND = GOLDMINE', '15-30 YEAR DEAL', 's'), 152: ('REAL ESTATE', 'HIGH-FOOTFALL BUSINESS', 's'),
153: ('', None, 'n'), 154: ('BONUS RULES', 'FOR YOU', 'h'), 155: ('CHECK DAILY', 'AVOID LOSSES', 'n'), 156: ('RULE 1', 'METER ZERO FIRST', 'c'), 157: ('RULE 2', 'ODD AMOUNT / FULL TANK', 'c'),
158: ('RULE 3', 'AIR, WATER, TOILET', 'c'), 159: ('RULE 4', 'FILTER PAPER TEST', 'c'), 160: ('PURE PETROL', 'LEAVES NO STAIN', 'c'), 161: ('RULE 5', 'EARLY FILL? SMALL GAIN', 'c'),
162: ('3-LINE RECAP', 'THE WHOLE MATH', 'c'), 163: ('TURNOVER', '₹2.83 CRORE', 'c'), 164: ('COMMISSION', '₹9,12,000', 'c'), 165: ('NET PROFIT', '≈ ₹3 LAKH', 's'),
166: ('YOUR TURN', 'ONE QUESTION', 'q'), 167: ('FUEL ONLY?', 'OR EXTRA BUSINESS?', 'q'), 168: ('COMMENT BELOW', 'TELL US', 'h'), 169: ('THE MORAL', 'REMEMBER THIS', 'h'),
170: ("DON'T BE FOOLED", 'BY TURNOVER', 'g'), 171: ('KNOW THE MARGIN', 'HIDDEN COSTS MATTER', 'h'), 172: ('LIKE + SUBSCRIBE', 'VISHAYAM ENNA', 'h'), 173: ('THANK YOU', 'NANDRI', 'h'),
}
CH = [12, 48, 78, 116, 137, 153]
PT = {12: 'REVENUE ILLUSION: ₹2.83 CRORE', 48: 'REAL COMMISSION PER LITRE', 78: 'THE EXPENSE DEDUCTIONS', 116: 'OWN LAND VS LEASE + EMI', 137: 'NON-FUEL INCOME SECRET', 153: 'SMART FUEL RULES FOR YOU'}
FORCE = {9: 3, 13: 2, 15: 2, 20: 3, 23: 3, 29: 4, 33: 3, 37: 2, 39: 2, 41: 2, 45: 3, 51: 2, 53: 2, 55: 2, 57: 3, 60: 3, 63: 2, 66: 2, 68: 2, 79: 2, 81: 4, 85: 2, 89: 2,
         92: 2, 94: 2, 96: 2, 98: 3, 101: 2, 104: 3, 107: 3, 111: 3, 117: 2, 119: 3, 123: 2, 128: 3, 131: 2, 134: 2, 138: 2, 140: 3, 143: 2, 145: 2, 147: 2, 149: 2, 156: 2, 158: 3, 162: 4, 172: 2}
_alt = [0]
INFO = {}
def inf(i, _k, **kw):
    _alt[0] += 1; INFO[i] = (_k, 'L1' if _alt[0] % 2 else 'L2', kw)
inf(0, 'bigstat', val=2.83, pre='₹', dec=2, unit='CRORE TURNOVER', cap='ONE PETROL BUNK, ONE MONTH', t_on=0.3, dur=2.2)
inf(1, 'bigstat', val=3, pre='₹', dec=0, unit='LAKH NET PROFIT', cap='WHAT THE OWNER KEEPS', t_on=0.3, dur=1.8)
inf(6, 'compare', L=('OWN LAND', '₹0 RENT', 'PROFIT STAYS', GR), R=('RENTED LAND', '₹1.5 L', 'RENT EVERY MONTH', RD), mid='VS')
inf(7, 'income', items=(('atm', 'ATM', 'EXTRA'), ('oil', 'ENGINE OIL', 'EXTRA'), ('ev', 'EV CHARGING', 'EXTRA')), title='WHY OWNERS RUN AFTER...', at=[0.5, 1.4, 2.3])
inf(9, 'clip3d', name='k_subscribe')
inf(13, 'station', kind='queue', title='MORNING RUSH', counter=('VEHICLES / MIN', 0, 10))
inf(15, 'station', kind='queue', title='MONEY RAIN?', col=YL)
inf(28, 'station', kind='queue', title='HIGHWAY BUNK', col=GR)
inf(136, 'station', kind='queue', title='VOLUME IS KING', counter=('VEHICLES / MIN', 0, 10), col=MG)
inf(19, 'compare', L=('TURNOVER', '₹2.83 CR', 'ALL SALES', CY), R=('PROFIT', '₹3 L', 'WHAT IS KEPT', GR), mid='≠')
inf(20, 'teashop')
inf(23, 'compare', L=('TEA SHOP', 'YOU SET', 'THE PRICE', GR), R=('PETROL BUNK', 'GOVT + OIL CO', 'SET THE PRICE', RD), mid='VS')
inf(26, 'bigstat', fixed='₹108.63', unit='PETROL / LITRE', cap='COIMBATORE, DEC 2026', t_on=0.3, dur=1.6, cap_at=1.6)
inf(27, 'bigstat', fixed='₹100.45', unit='DIESEL / LITRE', cap='ABOUT, DEC 2026', t_on=0.2, dur=1.4, cap_at=1.4)
inf(29, 'station', kind='sales', title='', counter=('LITRES / DAY', 0, 9000), col=GR)
inf(33, 'bars', items=(('PETROL / MONTH', 150000, YL, '1,50,000 L'), ('DIESEL / MONTH', 120000, CY, '1,20,000 L'), ('TOTAL / MONTH', 270000, GR, '2,70,000 L')), title='30 DAYS OF FUEL', at=0.3)
inf(37, 'eq', lines=(('1,50,000 L × ₹108.63', WH, 58), ('= ₹1,62,94,500', YL, 72)), title='PETROL SALES', at=[0.4, 6.2])
inf(39, 'eq', lines=(('1,20,000 L × ₹100.45', WH, 58), ('= ₹1,20,54,000', YL, 72)), title='DIESEL SALES', at=[0.4, 4.8])
inf(41, 'eq', lines=(('₹1,62,94,500', WH, 56), ('+ ₹1,20,54,000', WH, 56), ('= ₹2,83,48,500', YL, 72)), title='MONTHLY TURNOVER', at=[0.4, 1.6, 3.2])
inf(45, 'moneyflow', title='WHERE THE MONEY GOES')
inf(51, 'timeline', items=[('DEC 2024', 'LAST REVISION', True), ('DEC 2026', 'NO CHANGE', True)], title='COMMISSION RATE', foot='2 YEARS. SAME RATE.')
inf(53, 'eq', lines=(('BASE: ₹3,144 / KILOLITRE', WH, 52), ('1 KILOLITRE = 1,000 LITRES', CY, 48), ('= ₹3.14 / LITRE', YL, 72)), title='PETROL COMMISSION', at=[0.4, 3.0, 8.0])
inf(55, 'eq', lines=(('₹3.14 BASE COMMISSION', WH, 54), ('+ 0.87% OF BILLABLE PRICE', CY, 50), ('≈ ₹4 / LITRE', YL, 80)), title='TAMIL NADU PETROL', at=[0.4, 2.5, 6.4])
inf(57, 'eq', lines=(('BASE: ₹2,332 / KILOLITRE', WH, 52), ('= ₹2.33 / LITRE', YL, 62), ('+ 0.266% OF PRICE', CY, 50), ('≈ ₹2.60 / LITRE', GR, 76)), title='DIESEL COMMISSION', at=[0.4, 4.5, 7.2, 10.2])
inf(60, 'checklist', items=('STAFF SALARY  ▲', 'EB BILL  ▲', 'MAINTENANCE  ▲'), title='COSTS ARE RISING', col=RD, at=[3.2, 7.6, 11.0], nums=False)
inf(63, 'compare', L=('PETROL', '+ ₹1.50', 'ASKED FOR', YL), R=('DIESEL', '+ ₹2.50', 'ASKED FOR', YL), mid='+', at=(0.6, 3.2))
inf(66, 'eq', lines=(('1,50,000 L × ₹4', WH, 60), ('= ₹6,00,000', YL, 76)), title='PETROL GROSS', at=[0.4, 3.0])
inf(68, 'eq', lines=(('1,20,000 L × ₹2.60', WH, 60), ('= ₹3,12,000', YL, 76)), title='DIESEL GROSS', at=[0.4, 3.6])
inf(70, 'eq', lines=(('₹6,00,000', WH, 58), ('+ ₹3,12,000', WH, 58), ('= ₹9,12,000', YL, 80)), title='TOTAL GROSS COMMISSION', at=[0.5, 1.8, 3.4])
inf(71, 'moneyflow', title='₹2.83 CR → ₹9.12 L', at=0.5)
inf(77, 'compare', L=('PETROL PRICE', '₹108.63', 'PER LITRE', CY), R=('OWNER SHARE', '₹4', 'GROSS ONLY', GR), mid='→')
inf(79, 'ledger', rows=R3, shown=1, title='WHITEBOARD')
inf(81, 'checklist', items=('3 PUMP ATTENDANTS / SHIFT', '1 CASHIER OR SUPERVISOR', '1 WATCHMAN OR CLEANER', 'MINIMUM 9 STAFF'), title='WHO RUNS A BUNK', col=CY, at=[2.6, 5.6, 9.6, 12.4], nums=False)
inf(85, 'ledger', rows=R3, shown=2, title='AFTER STAFF')
inf(88, 'checklist', items=('DISPENSING MACHINES', 'CANOPY LIGHTS', 'CCTV + OFFICE AC', 'COMPRESSOR'), title='RUNS ON EB TARIFF', col=YL, at=[0.8, 2.3, 3.8, 5.3])
inf(89, 'bigstat', fixed='₹55,000', unit='EB + GENERATOR DIESEL', cap='EVERY MONTH', t_on=0.3, dur=1.3, cap_at=1.8)
inf(91, 'ledger', rows=R3, shown=3, title='AFTER POWER BILL')
inf(92, 'evap', show_money=False)
inf(94, 'evap', show_money=False)
inf(96, 'compare', L=('LEGAL LIMIT', '0.75%', 'HANDLING LOSS', RD), R=('WE USE', '0.5%', 'CONSERVATIVE', GR), mid='VS', at=(0.4, 6.6))
inf(98, 'eq', lines=(('1,50,000 L × 0.5% = 750 L', WH, 52), ('750 L × ₹108.63', CY, 56), ('≈ ₹81,000 LOST', RD, 80)), title='EVAPORATION MATHS', at=[0.4, 5.2, 8.6])
inf(101, 'evap', show_money=True)
inf(103, 'ledger', rows=R3, shown=4, title='AFTER EVAPORATION')
inf(104, 'flow', nodes=(('1', 'OIL COMPANY', 'LFR FEE'), ('2', '+18%', 'GST'), ('3', 'REPAIRS', 'UPKEEP')), title='4TH COST')
inf(107, 'eq', lines=(('LFR WITH GST ≈ ₹35,000', WH, 52), ('CALIBRATION + AUDIT ≈ ₹30,000', CY, 48), ('TOTAL ₹65,000', YL, 80)), title='LFR + MAINTENANCE', at=[0.4, 2.6, 6.8])
inf(110, 'ledger', rows=R3, shown=5, title='AFTER LFR')
inf(111, 'checklist', items=('UPI: ZERO CHARGE', 'CREDIT + FLEET CARD FEES', 'CASH HANDLING DIFFERENCES', 'TOTAL ≈ ₹30,000'), title='5TH COST', col=MG, at=[0.8, 4.4, 8.0, 12.0], nums=False)
inf(114, 'ledger', rows=R3, shown=6, title='AFTER ALL 5 COSTS')
inf(115, 'bars', items=(('GROSS COMMISSION', 912000, CY, '₹9,12,000'), ('AFTER 5 COSTS', 537000, GR, '₹5,37,000')), title='SHRINKING FAST', at=0.5)
inf(117, 'bigstat', fixed='₹5,37,000', unit='IN SENTHIL\'S HAND', cap='BEFORE LAND + LOAN', t_on=0.4, dur=1.4, cap_at=2.2)
inf(119, 'lease')
inf(122, 'ledger', rows=R4, shown=2, title='AFTER RENT')
inf(123, 'flow', nodes=(('1', 'TANK + CANOPY', 'SETUP'), ('2', 'DEPOSIT', '+ FIRST STOCK'), ('3', '₹30-50 L', 'LOAN')), title='SETUP LOAN')
inf(125, 'bigstat', fixed='₹85,000', unit='LOAN EMI / MONTH', cap='SALARY OF THE BANK', t_on=0.3, dur=1.4, cap_at=1.8)
inf(126, 'ledger', rows=R4, shown=3, title='FINAL: BEFORE TAX')
inf(127, 'bigstat', fixed='₹3,02,000', unit='NET PROFIT', cap='BEFORE TAX', t_on=0.3, dur=1.4, cap_at=1.8)
inf(128, 'compare', L=('MYTH', '₹5 LAKH', 'EVERY BUNK, EVERY MONTH', RD), R=('FACT', 'VOLUME', 'LOW SALES CAN LOSE', GR), mid='VS', at=(0.5, 7.0))
inf(131, 'station', kind='sales', title='', counter=('LITRES / DAY', 0, 3500), col=YL)
inf(133, 'compare', L=('GROSS', '₹3,57,000', 'SMALL TOWN BUNK', CY), R=('LEFT', '₹80K-1L', 'AFTER ALL COSTS', RD), mid='→', at=(0.4, 3.4))
inf(134, 'lease', own=True)
inf(140, 'compare', L=('FUEL', 'REGULATED', 'FIXED COMMISSION', RD), R=('NON-FUEL', 'UNREGULATED', 'PURE PROFIT', GR), mid='VS', at=(2.5, 7.4))
inf(143, 'income', items=(('oil', 'ENGINE OIL + LUBRICANTS', 'MARGIN BEATS FUEL'),), title='EXTRA INCOME 1', at=[0.6])
inf(145, 'income', items=(('atm', 'ATM KIOSK + SHOP RENT', '₹15,000 - ₹25,000 / MONTH'),), title='EXTRA INCOME 2', at=[0.6])
inf(147, 'income', items=(('shop', 'STORE + TEA SHOP', 'EXTRA PROFIT'), ('ev', 'CAR WASH + EV CHARGING', '₹60K - ₹1.5L / MONTH')), title='EXTRA INCOME 3', at=[0.6, 3.2])
inf(149, 'bars', items=(('LEASED BUNK', 302000, RD, '₹3.02 L'), ('OWN LAND + EXTRA', 520000, GR, '₹5 L +')), title='NET PROFIT / MONTH', at=3.0, vmax=560000)
inf(152, 'station', kind='queue', title='HIGH FOOTFALL = REAL ESTATE', col=MG)
inf(156, 'checklist', items=('METER ZERO FIRST', 'ODD AMOUNT OR FULL TANK'), title='FUEL SMART RULES', col=GR, at=[0.5, 5.2])
inf(158, 'checklist', items=('AIR, WATER, TOILET: FREE', 'FILTER PAPER TEST'), title='FUEL SMART RULES', col=GR, at=[0.5, 7.9], num0=3)
inf(161, 'evap', show_money=False)
inf(162, 'eq', lines=(('TURNOVER: ₹2,83,48,500', CY, 56), ('COMMISSION: ₹9,12,000', YL, 56), ('NET PROFIT: ≈ ₹3,02,000', GR, 62)), title='3-LINE RECAP', at=[3.6, 9.0, 13.8])
inf(172, 'subscribe_end')
CAM = {0: dict(shake=20), 1: dict(shake=14, push=0.05), 2: dict(push=0.05), 12: dict(punch=0.16, shake=14), 42: dict(shake=12), 45: dict(push=0.04), 70: dict(shake=12),
       102: dict(shake=12), 118: dict(shake=14), 126: dict(shake=16, push=0.05), 127: dict(push=0.05), 151: dict(shake=12), 165: dict(push=0.05)}
MUSIC = {44: ('tension', 0.10), 71: ('tension', 0.09), 117: ('tension', 0.10), 126: ('tension', 0.10), 139: ('curious', 0.09), 142: ('uplift', 0.10), 151: ('uplift', 0.11), 169: ('warm', 0.10), 170: ('warm', 0.09)}
WID = {}
PARTNER = {}
CALL = {}
TM = {2: ['a10', 'b01'], 3: ['a01'], 4: ['b02'], 5: ['a06'], 8: ['b06'], 17: ['b04', 'a02'], 43: ['b01'], 49: ['b02', 'a03'], 50: ['a05'], 65: ['a03', 'a04'],
      72: ['a10'], 75: ['b05'], 138: ['b03'], 151: ['a08'], 154: ['b06'], 155: ['a09'], 167: ['a09', 'b03'], 170: ['a07', 'b01'], 171: ['a05']}

# ======================= Parts 2-6 revision with the user's new pictures (c..l tiles) =======================
for _k in (51, 60, 63, 81, 92, 94, 104, 111, 119, 123, 125, 128, 143, 145, 147, 152, 156, 158, 161, 162, 172, 136, 140):
    INFO.pop(_k, None)
for _k in (156, 158, 162, 119, 140, 163):
    FORCE.pop(_k, None)
FORCE.update({119: 2, 140: 2, 159: 2, 163: 3})
HD[145] = ('ATM + SHOP RENT', '₹15K - ₹25K / MONTH', 'h'); HD[147] = ('STORE, TEA, WASH, EV', '₹60K - ₹1.5L / MONTH', 's')
HD[163] = ('TURNOVER', '₹2.83 CRORE', 'c')
inf(121, 'lease')
inf(140, 'compare', L=('FUEL', 'REGULATED', 'FIXED COMMISSION', RD), R=('NON-FUEL', 'UNREGULATED', 'PURE PROFIT', GR), mid='VS', at=(0.4, 3.6))
inf(94, 'evap', show_money=False)
inf(155, 'station', kind='queue', title='EVERY FILL-UP COUNTS', col=GR)
inf(163, 'eq', lines=(('TURNOVER: ₹2,83,48,500', CY, 56), ('COMMISSION: ₹9,12,000', YL, 56), ('NET PROFIT: ≈ ₹3,02,000', GR, 62)), title='3-LINE RECAP', at=[0.3, 5.7, 10.4])
inf(172, 'clip3d', name='k_subscribe_end')
TM.update({
 49: ['c05', 'c01'], 50: ['c02', 'c04'], 51: ['c03', 'd04'], 60: ['c07', 'c06', 'd03'], 63: ['c08', 'd05'], 65: ['c09', 'd02'], 72: ['c10', 'a10'],
 74: ['d06'], 75: ['b05'], 76: ['a03', 'd01'],
 81: ['e01', 'f04', 'e02'], 87: ['e03'], 88: ['f05', 'e04'], 92: ['e05', 'e06', 'e07'], 104: ['e08', 'f01', 'f03'], 111: ['e09', 'f02', 'e10'],
 119: ['h06', 'g08', 'h02', 'g02'], 121: [], 123: ['g03', 'g04', 'h01'], 125: ['g05', 'h05'], 128: ['g09', 'h03', 'g10', 'h04'], 136: ['g06', 'g07'],
 138: ['b03'], 142: ['i08'], 143: ['i01', 'i02', 'j01'], 145: ['i03', 'j02', 'j04'], 147: ['i04', 'j05', 'i05', 'i06', 'i07', 'j03'], 151: ['a08', 'i09'], 152: ['i10', 'j06'],
 154: ['l01'], 155: [], 156: ['k01'], 157: ['k02', 'l05'], 158: ['k03', 'f06', 'k08'], 159: ['k04', 'k05'], 161: ['k06', 'k07'], 162: ['k09'],
 166: ['k10', 'a09'], 168: ['l02', 'l03'], 170: ['l04', 'a07'], 171: ['l06', 'a05'],
})
for _k in (131, 133, 134, 149): pass
# --- second pass: keep 2D share >= 20%, use every picture
inf(138, 'station', kind='queue', title='WHY INVEST CRORES?', col=YL)
TM.update({138: [], 119: ['h06', 'g08', 'h02', 'g02', 'g01'], 155: ['a04'], 159: ['k04', 'k05', 'k06', 'k07'], 161: [],
           166: ['k10', 'a09', 'b03', 'l02', 'l03'], 168: [], 171: ['l06', 'a05', 'l04', 'a07'], 170: []})
inf(161, 'evap', show_money=False)
inf(168, 'station', kind='queue', title='YOUR ANSWER BELOW', col=MG)
inf(170, 'teashop')
FORCE.update({168: 2})
INFO.pop(155, None)
inf(77, 'moneyflow', title='₹108.63 → OWNER GETS ₹4', big=('EVERYTHING ELSE', 96, RD), small=('OWNER GROSS', 4, GR), at=0.6)


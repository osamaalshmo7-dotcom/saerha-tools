const {test}=require('node:test');
const a=require('node:assert/strict');
const calc=require('./dist/calc.js'), m=require('./dist/money.js');
const cases=[
['commission','USD',['١٠٠','٢٠'],12500n],['commission','USD',['10','100'],null],['commission','JPY',['100','3'],104n],
['net','KWD',['4.311','12.345'],-8034n],['net','USD',['-2','4'],null],
['margin','USD',['100','70'],3000n],['margin','USD',['0','70'],null],['margin','USD',['50','75'],-5000n],
['discount','USD',['80','25'],6000n],['discount','USD',['0.01','50'],1n],['discount','USD',['2','101'],null],
['project','SAR',['20','5','15'],11500n],['project','USD',['2','2.25','1'],550n],
['hourly','USD',['80','3'],2667n],['hourly','USD',['6','0'],null],['hourly','JPY',['100','3'],34n],
['break-even','EUR',['100','8','5'],34n],['break-even','EUR',['100','5','5'],null],['break-even','EUR',['100','4','5'],null],
['net','GBP',['1,000','1'],null],['net','XYZ',['1','2'],null],['net','EUR',['1.001','1'],null],
];
for(let i=0;i<cases.length;i++){const [k,c,r,v]=cases[i];test(k+' '+c+' case '+(i+1),()=>a.equal(calc(k,c,r),v));}
test('negative formatting',()=>a.equal(m.format(-8034n,3),'-8.034'));
test('invoice exact rounding and multi currency',()=>{a.equal(m.line('2.5','1.13','EUR'),283n);a.equal(m.line('2.5','113','JPY'),283n);a.equal(m.line('1','1.01','JPY'),null);a.equal(m.line('١','١٫١٢٣','KWD'),1123n);});

const cashTool=require('./dist/calc.js');
test('monthly expenses category sum',()=>a.equal(cashTool('monthly-expenses','USD',['250','150','50']),45000n));
test('monthly expenses rejects negative and precision loss',()=>{a.equal(cashTool('monthly-expenses','USD',['1','-2','0']),null);a.equal(cashTool('monthly-expenses','JPY',['1.2','2','0']),null);});
test('monthly expenses Arabic digits and IQD fractions',()=>a.equal(cashTool('monthly-expenses','IQD',['١٠٫١٢٥','٠','٠٫٠٠١']),10126n));

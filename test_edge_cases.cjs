const assert = require('node:assert/strict');
const calc = require('./dist/calc.js');
const { format } = require('./dist/money.js');
assert.equal(calc('commission','USD',['101.01','17.5']),12244n);
assert.equal(calc('discount','KWD',['0.035','50']),18n);
assert.equal(calc('break-even','EUR',['21','2.39','0.49']),12n);
assert.equal(format(calc('monthly-expenses','IQD',['١٠','٢٥','٥']),3),'40.000');
console.log('PASS: 4 independently specified edge cases');

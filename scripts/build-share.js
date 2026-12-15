// Dumps the product list from products.js to scripts/products.json
// so the share-card/page builder (python) reads the same single source of truth.
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const src = fs.readFileSync(path.join(root, 'products.js'), 'utf8');
const sandbox = { window: {} };
new Function('window', src)(sandbox.window);
const products = sandbox.window.ZIA_PRODUCTS || [];
fs.writeFileSync(path.join(__dirname, 'products.json'), JSON.stringify(products, null, 2));
console.log('products.js ->', products.length, 'products');

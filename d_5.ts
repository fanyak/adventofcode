const input = '[1->9] [*7] [oct] [0->9] [3] [bksp] [*9] [/2] [6]]'
const choose_at_most = 3 // at most
const a = input.split(/\s/)
const n = a.length

type Index = number & { __brand: 'Index' };

const Identity = (i: Index | Index[]) => i

const d: Index[] = a.map((el,i): Index => i as Index)

function factorial(d: number) {
  let factorial = 1
  let j = d
  while (j > 0) {
    factorial = factorial*j--  
  }
  return factorial
}

//console.log(factorial(n)/factorial(n-choose_at_most))
console.log(factorial(n)/(factorial(choose_at_most) *factorial(n-choose_at_most)))
// console.log(factorial(n)/(factorial(choose_at_most) *factorial(n-(choose_at_most-1))))
// console.log(factorial(n)/(factorial(choose_at_most) *factorial(n-(choose_at_most-2))))

function *permute(a: (Index)[], n:number): Generator<Array<Index>> {
  if (n <= 1) yield a.slice(); // base case0.
  else for (let i = 0; i < n; i++) {
    yield *permute(a, n - 1);
    const j = n % 2 ? 0 : i;
    [a[n-1], a[j]] = [a[j], a[n-1]];
  }
}

function pairs(p: Index[] | Index[][], k: Index[] | Index[][] = d): Index[][] {
  const res:Index[][] = []
  for (let i=0; i<p.length; i++) {
    const offset=Math.max(...[p[i]].flatMap(Identity))+1
    for (let j=offset; j<k.length; j++) { 
      res.push([p[i],k[j]].flatMap(Identity))
    }     
  }
  return res
}
console.log(pairs(d))
//console.log(d)

console.log(pairs(pairs(d)))

console.log(pairs(pairs(pairs(d))).length)


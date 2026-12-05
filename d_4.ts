let s = 'robygv'
// let t = 'rgbrgbrgbr'
// let t= 'o??v???y'
// let t = '?rv'
// let t = '??bg?v??'
// let t = '??b?????'
// let t = '???'
let t = 'oo?o'

// function getbar(t: string): number {
//   let m = ''
//   for (let c of t) {
//     if (c == '?' || m.includes(c)) continue
//     m+=c
//   }
//   if (m.length == 0) return 1;
//   let res = m.length
//   let candidate = t.slice(0, res)
//   let j = 0
//   for (let c=0; c <t.length; c++) {
//     if (j == candidate.length) j=0 // repeat substring
//     if (t[c] == candidate[j] || t[c] == '?' || candidate[j] == '?') { 
//       j++     
//     } else {
//       res++
//       candidate = t.slice(0,res) 
//       j=0   
//     }      
//   }
//   return res
// }

function getbar(t: string): number {
  const uniq = new Set(t.replaceAll('?', '')).size;

  for (let p = Math.max(1, uniq); p <= t.length; p++) {
    const instructions = new Array(p).fill('?');
    let valid = true;

    for (let i = 0; i < t.length; i++) {
      if (t[i] === '?') continue;

      const pos = i % p;

      if (instructions[pos] !== '?' &&
          instructions[pos] !== t[i]) {
        valid = false;
        break;
      }

      instructions[pos] = t[i];
    }

    if (valid) return p;
  }

  return t.length;
}

// console.log(getbar(t))

function getAllBar(a: string[]) {
  let counter = 0;
  for (const el of a) {
    counter += getbar(el)
  }
  return (counter)
}

console.log(getAllBar(['rgbrgbrgbr','o??v???y','?rv','??bg?v??','??b?????','???']))

fetch('http://localhost:8000/4.txt')
.then((res: Response) =>res.text())
.then((r:string) => r.split('\n'))
.then(r => {console.log(r.length); return r}) 
.then(getAllBar)
.then(console.log)

fetch('http://localhost:8000/4.txt')
.then((res: Response) =>res.text())
.then((r:string) => r.split('\n'))
.then(r => r.map(s => s.trim()).join(''))
.then(getbar)
.then(console.log)
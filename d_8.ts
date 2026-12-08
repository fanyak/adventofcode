export {}
// const seed: string ='abcde'
// const starts_at: number = 60 + 100000000000000
// const l = 8

const seed: string ='scqtfwkp'
const starts_at: number = 1324 + 100000000000000 
const l = 16


let n = 0;
let lng = seed.length
const lengths: number[] = []
while(lng<starts_at + l) {
  lng+=n+1
  lengths.push(lng)
  n++
}
console.log('iterations', n)

// function get_upd(s: string, iterations: number) {
//   for(let N = 0; N < iterations; N++) {
//     const items_to_be_added = N+1
//     let tmp:string[] = new Array(N)
//     for (let p=0; p<=N; p++) { 
//       // `starts_at` must be between [p, N] because that is how many characters were added in the iteration
//       let p_origin = 2 * N - p
//       tmp[p] = s[p_origin] // we don't want to construct the string

//     }
//     s=s+tmp.join('')
//   }
//   console.log(s.length,(((n)*(n+1))/2) )
//   return s
// }

//console.log(get_upd(seed, n).slice(starts_at-1, starts_at+l-1))

const items_added_at_n = (n:number) => n+1 // items added at n iteration for zero-based index loop

function matchIndexToIteration(i:number): number[] {
  const it = lengths.findIndex(upper_bound => upper_bound -1 >= i)
  return [it, i-(lengths[it]-(items_added_at_n(it)))]
}

function get_all_from_last_iteration(n: number, p:number) {
   if(p > n ) {
    throw ('error')
  }
  const index_of_appended_value_at_n = (p:number, n_:number=n) => 2*n_-p // index at the previous iteratation 
  const _p= index_of_appended_value_at_n(p)
  if(_p < seed.length) {
    return seed[_p]
  }
  const [it, i] = matchIndexToIteration(_p)
    return get_all_from_last_iteration(it, i) 
 }

function res(i:number) {
  let [it, p]=matchIndexToIteration(i)
  let s =''
  while(p < items_added_at_n(it)) {
    s = s + get_all_from_last_iteration(it,p)
    p++
  }
  return s
}
console.log(res(starts_at-1).slice(0,l))
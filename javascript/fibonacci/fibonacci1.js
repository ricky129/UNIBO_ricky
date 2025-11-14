function fibonacci(n) {
  let Output;
  if (n == 1) {
    Output = [0];
    return Output;
  } else if (n == 2) {
    Output = [0, 1];
    return Output;
  } else Output = [0, 1];
  let somma;
  while (Output.length < n) {
    somma = Output[Output.length - 1] + Output[Output.length - 2];
    Output.push(somma);
  }
  return { Output, somma };
}

console.log('numeri di fibonacci(12):', { Output: fibonacci(12).Output });
console.log('somma:', { somma: fibonacci(12).somma });

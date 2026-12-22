% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 1 - Introduction to AI and Intelligent Agents
% Practical : 2 - Arithmetic, Factorial and Fibonacci using recursion
% Run       : swipl -g main -t halt Unit_1/Practical_02_arithmetic_factorial_fibonacci.pl

% ---------- ARITHMETIC ----------
arithmetic(X, Y) :-
    Sum is X + Y,
    Diff is X - Y,
    Prod is X * Y,
    format('  ~w + ~w   = ~w~n', [X, Y, Sum]),
    format('  ~w - ~w   = ~w~n', [X, Y, Diff]),
    format('  ~w * ~w   = ~w~n', [X, Y, Prod]),
    (   Y =:= 0
    ->  writeln('  Division by zero is not allowed')
    ;   Quot is X / Y,
        IntQ is X // Y,
        Rem is X mod Y,
        format('  ~w / ~w   = ~w~n', [X, Y, Quot]),
        format('  ~w // ~w  = ~w~n', [X, Y, IntQ]),
        format('  ~w mod ~w = ~w~n', [X, Y, Rem])
    ),
    Pow is X ** Y,
    format('  ~w ** ~w  = ~w~n', [X, Y, Pow]).

% ---------- FACTORIAL ----------
% Base case: 0! = 1.  Recursive case: N! = N * (N-1)!
factorial(0, 1).
factorial(N, F) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, F1),
    F is N * F1.

% ---------- FIBONACCI ----------
% fib(N, F): F is the Nth term, starting from fib(0) = 0, fib(1) = 1
fib(0, 0).
fib(1, 1).
fib(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fib(N1, F1),
    fib(N2, F2),
    F is F1 + F2.

% fib_series(Count, A, B, List): faster version, carries the last two terms
fib_series(0, _, _, []).
fib_series(N, A, B, [A|Rest]) :-
    N > 0,
    C is A + B,
    N1 is N - 1,
    fib_series(N1, B, C, Rest).

main :-
    writeln('Arithmetic operations on 17 and 5:'),
    arithmetic(17, 5),
    nl, writeln('Factorial:'),
    forall(member(N, [0, 1, 5, 10, 20]),
           ( once(factorial(N, F)), format('  ~w! = ~w~n', [N, F]) )),
    ( factorial(-3, _) -> true ; writeln('  -3! is not defined (goal fails)') ),
    nl, once(fib(10, F10)),
    format('Fibonacci term number 10 (counting from 0) = ~w~n', [F10]),
    once(fib_series(15, 0, 1, Series)),
    format('First 15 terms: ~w~n', [Series]).

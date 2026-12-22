% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 2 - Problem Solving and Searching
% Practical : 10 - Simulated Annealing compared with Hill Climbing
% Run       : swipl -g main -t halt Unit_2/Practical_10_simulated_annealing.pl

% Problem: maximize f(x) = x * sin(x)  for 0 <= x <= 18
% There are three peaks, so plain hill climbing can get stuck:
%   x = 2.03  f = 1.82    (local)
%   x = 7.98  f = 7.92    (local)
%   x = 14.21 f = 14.17   (global)

f(X, Y) :- Y is X * sin(X).
low(0.0).
high(18.0).

clamp(X, Y) :- low(L), high(H), Y is max(L, min(H, X)).

% ---------- HILL CLIMBING ----------
hill_climb(X, Step, Result) :-
    f(X, Y),
    A is X + Step, B is X - Step,
    clamp(A, A1), clamp(B, B1),
    f(A1, FA), f(B1, FB),
    max_member(V-N, [FA-A1, FB-B1]),
    V > Y, !,
    hill_climb(N, Step, Result).
hill_climb(X, _, X).

% ---------- SIMULATED ANNEALING ----------
% anneal(Current, Best, Temperature, Result)
anneal(_, Best, T, Best) :- T < 0.01, !.
anneal(X, Best, T, Result) :-
    random(R1),
    Guess is X + (R1 - 0.5) * 8,
    clamp(Guess, New),
    f(X, FX), f(New, FN),
    Delta is FN - FX,
    ( accept(Delta, T) -> X1 = New ; X1 = X ),
    f(X1, F1), f(Best, FB),
    ( F1 > FB -> Best1 = X1 ; Best1 = Best ),
    T1 is T * 0.998,             % slow cooling
    anneal(X1, Best1, T1, Result).

% A better point is always accepted. A worse point is accepted with
% probability e^(Delta/T), which shrinks as the temperature falls.
accept(Delta, _) :- Delta > 0, !.
accept(Delta, T) :- random(R), R < exp(Delta / T).

% ---------- COMPARISON ----------
reached_global(X) :- f(X, Y), Y > 14.0.

yes_no(X, yes) :- reached_global(X), !.
yes_no(_, no).

compare(Start) :-
    hill_climb(Start, 0.01, H), f(H, FH), yes_no(H, GH),
    anneal(Start, Start, 20.0, S), f(S, FS), yes_no(S, GS),
    format('~1f~t~8|x = ~2f~t~20|f = ~2f~t~32|~w~t~42|x = ~2f~t~54|f = ~2f~t~66|~w~n',
           [Start, H, FH, GH, S, FS, GS]).

main :-
    set_random(seed(42)),              % same random numbers on every run
    writeln('Maximize f(x) = x*sin(x) on [0, 18], global peak at x = 14.21, f = 14.17'), nl,
    format('~w~t~8|~w~t~42|~w~n', ['Start', 'Hill Climbing', 'Simulated Annealing']),
    format('~t~32|~w~t~42|~t~66|~w~n', ['global?', 'global?']),
    forall(member(S, [1.0, 3.0, 6.0, 9.0, 12.0, 16.0]), compare(S)),
    nl,
    findall(X, ( between(1, 100, _), random(R), X is R * 18 ), Starts),
    aggregate_all(count, ( member(X, Starts), hill_climb(X, 0.01, H), reached_global(H) ), HC),
    aggregate_all(count, ( member(X, Starts), anneal(X, X, 20.0, A), reached_global(A) ), SA),
    writeln('Global peak reached from 100 random starting points:'),
    format('  Hill Climbing       : ~w / 100~n', [HC]),
    format('  Simulated Annealing : ~w / 100~n', [SA]).

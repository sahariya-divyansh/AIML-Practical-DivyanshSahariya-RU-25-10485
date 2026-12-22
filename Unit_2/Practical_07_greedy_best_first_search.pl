% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 2 - Problem Solving and Searching
% Practical : 7 - Greedy Best-First Search
% Run       : swipl -g main -t halt Unit_2/Practical_07_greedy_best_first_search.pl

% Map of Romania (Russell and Norvig, AI: A Modern Approach).
% road(City1, City2, DistanceInKm), roads work in both directions
road(arad, zerind, 75).            road(arad, sibiu, 140).
road(arad, timisoara, 118).        road(zerind, oradea, 71).
road(oradea, sibiu, 151).          road(timisoara, lugoj, 111).
road(lugoj, mehadia, 70).          road(mehadia, drobeta, 75).
road(drobeta, craiova, 120).       road(craiova, rimnicu_vilcea, 146).
road(craiova, pitesti, 138).       road(sibiu, fagaras, 99).
road(sibiu, rimnicu_vilcea, 80).   road(rimnicu_vilcea, pitesti, 97).
road(fagaras, bucharest, 211).     road(pitesti, bucharest, 101).

% h(City, StraightLineDistanceToBucharest)
h(arad, 366).       h(zerind, 374).    h(oradea, 380).
h(sibiu, 253).      h(timisoara, 329). h(lugoj, 244).
h(mehadia, 241).    h(drobeta, 242).   h(craiova, 160).
h(fagaras, 176).    h(pitesti, 100).   h(rimnicu_vilcea, 193).
h(bucharest, 0).

next(X, Y, D) :- road(X, Y, D).
next(X, Y, D) :- road(Y, X, D).

% Greedy search expands the node with the smallest h(n) and ignores the
% distance already travelled.
% Open list entries: H-node(City, CostSoFar, PathInReverse)

greedy([_-node(Goal, Cost, Rev)|_], Goal, _, Path, Cost) :- !,
    reverse(Rev, Path).
greedy([H-node(City, Cost, Rev)|Open], Goal, Closed, Path, Total) :-
    (   memberchk(City, Closed)
    ->  greedy(Open, Goal, Closed, Path, Total)
    ;   format('  expand ~w (h = ~w)~n', [City, H]),
        findall(H1-node(Next, Cost1, [Next|Rev]),
                ( next(City, Next, D), \+ memberchk(Next, [City|Closed]),
                  h(Next, H1), Cost1 is Cost + D ),
                Children),
        append(Open, Children, Open1),
        keysort(Open1, Sorted),
        greedy(Sorted, Goal, [City|Closed], Path, Total)
    ).

solve(Start) :-
    format('Greedy Best-First Search from ~w to bucharest~n', [Start]),
    h(Start, H),
    greedy([H-node(Start, 0, [Start])], bucharest, [], Path, Cost),
    atomic_list_concat(Path, ' -> ', Text),
    format('  Path: ~w~n  Cost: ~w km~n~n', [Text, Cost]).

main :-
    solve(arad),
    solve(timisoara),
    writeln('Note: the shortest route from arad is 418 km (see Practical 8), so'),
    writeln('greedy search is quick but does not always give the optimal path.').

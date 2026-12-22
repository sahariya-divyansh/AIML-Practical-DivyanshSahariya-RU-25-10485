% Name      : Divyansh Sahariya
% ERP ID    : RU-25-10485
% Unit      : 2 - Problem Solving and Searching
% Practical : 8 - A* Search
% Run       : swipl -g main -t halt Unit_2/Practical_08_a_star_search.pl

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

% A* expands the node with the smallest f(n) = g(n) + h(n), where
%   g(n) = distance travelled so far,  h(n) = estimated distance left.
% h never overestimates here (straight-line distance), so A* is optimal.
% Open list entries: F-node(City, G, PathInReverse)

astar([_-node(Goal, G, Rev)|_], Goal, _, Path, G) :- !,
    reverse(Rev, Path).
astar([F-node(City, G, Rev)|Open], Goal, Closed, Path, Total) :-
    (   memberchk(City, Closed)
    ->  astar(Open, Goal, Closed, Path, Total)
    ;   h(City, H),
        format('  expand ~w~t~26|g = ~w~t~36|h = ~w~t~46|f = ~w~n', [City, G, H, F]),
        findall(F1-node(Next, G1, [Next|Rev]),
                ( next(City, Next, D), \+ memberchk(Next, [City|Closed]),
                  G1 is G + D, h(Next, H1), F1 is G1 + H1 ),
                Children),
        append(Open, Children, Open1),
        keysort(Open1, Sorted),
        astar(Sorted, Goal, [City|Closed], Path, Total)
    ).

% Checks the answer by trying every possible route without a repeated city.
route(Goal, Goal, _, 0).
route(X, Goal, Seen, Cost) :-
    X \= Goal,
    next(X, Y, D), \+ memberchk(Y, Seen),
    route(Y, Goal, [Y|Seen], C1),
    Cost is C1 + D.

solve(Start) :-
    format('A* Search from ~w to bucharest~n', [Start]),
    h(Start, H),
    astar([H-node(Start, 0, [Start])], bucharest, [], Path, Cost),
    atomic_list_concat(Path, ' -> ', Text),
    format('  Path: ~w~n  Cost: ~w km~n', [Text, Cost]),
    aggregate_all(min(C), route(Start, bucharest, [Start], C), Best),
    format('  Smallest cost found by checking every route: ~w km~n~n', [Best]).

main :- solve(arad), solve(timisoara).

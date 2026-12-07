from lo_trinh import Route


def tao_route(values):
    route = Route()
    for value in values:
        route.append(value)
    return route


def test_insert_route_rong():
    route = Route()
    route.insert(0, "A")
    assert route.stops() == ["A"]


def test_insert_khi_day():
    route = tao_route(["A", "B", "C", "D"])
    route.insert(2, "X")
    assert route.stops() == ["A", "B", "X", "C", "D"]


def test_insert_chi_so_am():
    route = tao_route(["A", "B", "C"])
    route.insert(-1, "X")
    assert route.stops() == ["A", "B", "X", "C"]


def test_insert_chi_so_vuot():
    route = tao_route(["A", "B"])
    route.insert(99, "X")
    assert route.stops() == ["A", "B", "X"]

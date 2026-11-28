def test_a_signed_in_member_reaches_their_own_page(signed_in):
    member = signed_in(role="member")
    redirect = member.app.get("/me", status=303)
    redirect.follow(headers={"Accept": "application/json"}, status=200)

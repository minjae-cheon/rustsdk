use number_parser::parse_numbers;

#[test]
fn parses_whitespace() {
    let values = parse_numbers("10  20\t30").unwrap();
    assert_eq!(values, [10, 20, 30]);
}

#[test]
fn rejects_invalid_number() {
    assert!(parse_numbers("10 x 30").is_err());
}

#[test]
fn accepts_empty_input() {
    assert!(parse_numbers("").unwrap().is_empty());
}

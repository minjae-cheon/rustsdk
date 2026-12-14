use number_parser::parse_numbers;

fn main() {
    for input in ["10 20 30", "10 x 30", ""] {
        match parse_numbers(input) {
            Ok(values) => println!("{values:?}"),
            Err(_) => println!("invalid number"),
        }
    }
}

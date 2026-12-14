use std::num::ParseIntError;

pub fn parse_numbers(input: &str) -> Result<Vec<u32>, ParseIntError> {
    let mut numbers = Vec::new();
    for token in input.split_whitespace() {
        numbers.push(token.parse()?);
    }
    Ok(numbers)
}

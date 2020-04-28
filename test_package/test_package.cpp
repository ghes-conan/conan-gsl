#include <gsl/gsl>
#include <iostream>

int main() {
  char stack_string[] = "Hello";
  gsl::string_span<> v = gsl::ensure_z(stack_string);

  std::cout << "hello world\n";
  return 0;
}

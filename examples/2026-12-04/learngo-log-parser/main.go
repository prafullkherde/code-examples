package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
	"sort"
	"strconv"
	"strings"
)

func parseLog(input io.Reader) (map[string]int, error) {
	visits := make(map[string]int)
	scanner := bufio.NewScanner(input)

	for lineNumber := 1; scanner.Scan(); lineNumber++ {
		line := strings.TrimSpace(scanner.Text())
		if line == "" {
			continue
		}

		fields := strings.Fields(line)
		if len(fields) != 2 {
			return nil, fmt.Errorf("wrong input: [%s] (line #%d)", line, lineNumber)
		}

		count, err := strconv.Atoi(fields[1])
		if err != nil || count < 0 {
			return nil, fmt.Errorf("wrong input: %q (line #%d)", fields[1], lineNumber)
		}
		visits[fields[0]] += count
	}

	if err := scanner.Err(); err != nil {
		return nil, fmt.Errorf("read input: %w", err)
	}
	return visits, nil
}

func formatReport(visits map[string]int) string {
	var output strings.Builder
	fmt.Fprintf(&output, "%-35s%s\n", "DOMAIN", "VISITS")
	output.WriteString(strings.Repeat("-", 45) + "\n")

	domains := make([]string, 0, len(visits))
	total := 0
	for domain, count := range visits {
		domains = append(domains, domain)
		total += count
	}
	sort.Strings(domains)

	for _, domain := range domains {
		fmt.Fprintf(&output, "%-35s%d\n", domain, visits[domain])
	}
	fmt.Fprintf(&output, "%-35s%d", "TOTAL", total)
	return output.String()
}

func main() {
	visits, err := parseLog(os.Stdin)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	fmt.Println(formatReport(visits))
}

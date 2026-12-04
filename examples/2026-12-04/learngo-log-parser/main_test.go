package main

import (
	"errors"
	"io"
	"reflect"
	"strings"
	"testing"
)

func TestParseLogAggregatesAndIgnoresBlankLines(t *testing.T) {
	input := "blog.golang.org 30\n\ngolang.org 10\nblog.golang.org 2\nzero.example 0\n"

	got, err := parseLog(strings.NewReader(input))
	if err != nil {
		t.Fatalf("parseLog returned an error: %v", err)
	}
	want := map[string]int{
		"blog.golang.org": 32,
		"golang.org":      10,
		"zero.example":    0,
	}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("parseLog = %#v, want %#v", got, want)
	}
}

func TestParseLogRejectsMalformedLines(t *testing.T) {
	for _, input := range []string{
		"only-domain\n",
		"domain.example 1 extra\n",
	} {
		_, err := parseLog(strings.NewReader(input))
		if err == nil || !strings.Contains(err.Error(), "line #1") {
			t.Errorf("parseLog(%q) error = %v, want line-numbered error", input, err)
		}
	}
}

func TestParseLogRejectsNonNumericAndNegativeCounts(t *testing.T) {
	for _, count := range []string{"many", "-2"} {
		_, err := parseLog(strings.NewReader("domain.example " + count + "\n"))
		if err == nil || !strings.Contains(err.Error(), "line #1") {
			t.Errorf("parseLog count %q error = %v, want line-numbered error", count, err)
		}
	}
}

type failingReader struct{}

func (failingReader) Read([]byte) (int, error) {
	return 0, errors.New("input failed")
}

func TestParseLogReturnsReaderErrors(t *testing.T) {
	_, err := parseLog(failingReader{})
	if err == nil || !strings.Contains(err.Error(), "read input") {
		t.Fatalf("parseLog error = %v, want wrapped reader error", err)
	}
}

func TestFormatReportSortsDomainsAndTotalsVisits(t *testing.T) {
	got := formatReport(map[string]int{"z.example": 2, "a.example": 3})
	want := "DOMAIN                             VISITS\n" +
		"---------------------------------------------\n" +
		"a.example                          3\n" +
		"z.example                          2\n" +
		"TOTAL                              5"
	if got != want {
		t.Fatalf("formatReport = %q, want %q", got, want)
	}
}

func TestParseLogReportsScannerErrors(t *testing.T) {
	_, err := parseLog(io.LimitReader(strings.NewReader(strings.Repeat("x", 70_000)), 70_000))
	if err == nil {
		t.Fatal("parseLog should report an overlong input line")
	}
}

CC       := gcc
CFLAGS   := -Wall -Wextra -std=c11
DBGFLAGS := -g -O0 -Wall -Wextra -std=c11
BINDIR   := bin
SRCDIR   := src

TARGETS := $(BINDIR)/pcb_table $(BINDIR)/pcb_memory_check

.PHONY: all debug run clean

all: $(BINDIR) $(TARGETS)

$(BINDIR):
	mkdir -p $(BINDIR)

$(BINDIR)/%: $(SRCDIR)/%.c | $(BINDIR)
	$(CC) $(CFLAGS) $< -o $@

debug: CFLAGS := $(DBGFLAGS)
debug: clean all

run: all
	@echo "=== pcb_table ===" && ./$(BINDIR)/pcb_table
	@echo "=== pcb_memory_check ===" && ./$(BINDIR)/pcb_memory_check

clean:
	rm -rf $(BINDIR)

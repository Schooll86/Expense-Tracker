filtered = [x for x in filtered if x["category"] == category]

        self.refresh_table(filtered)

    # ---------------- Sum ----------------
    def calculate_sum(self):
        from_d = self.from_date.get()
        to_d = self.to_date.get()

        try:
            from_d = datetime.strptime(from_d, "%Y-%m-%d")
            to_d = datetime.strptime(to_d, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите даты в формате YYYY-MM-DD")
            return

        total = 0

        for item in self.data:
            item_date = datetime.strptime(item["date"], "%Y-%m-%d")

            if from_d <= item_date <= to_d:
                total += item["amount"]

        self.sum_label.config(text=f"Сумма: {total}")


# ---------------- Run ----------------
root = tk.Tk()
app = ExpenseTracker(root)
root.mainloop()

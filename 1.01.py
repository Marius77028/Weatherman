import tkinter as tk

root = tk.Tk()

class app:

    def __init__(self,root):
        self.root = root
        self.root.title("Arbejds timer")
        self.root.geometry("350x360")
        self.root.resizable(False,False)
        # These are the labels that displays information for the user for each corresponding entry.
        tk.Label(root, text="Start Time:").grid(row=0, column=2)
        tk.Label(root, text="Start Minut:").grid(row=1, column=2)
        tk.Label(root, text="Slut Time:").grid(row=2, column=2)
        tk.Label(root, text="Slut Minut:").grid(row=3, column=2)

        # These variables stores the user input from the Entries.
        self.start_time_int = tk.IntVar()
        self.start_minut_int = tk.IntVar()
        self.slut_time_int = tk.IntVar()
        self.slut_minut_int = tk.IntVar()

        # These entries take in the user inputs for work hours.
        tk.Entry(root, textvariable=self.start_time_int).grid(row=0,column=3)
        tk.Entry(root, textvariable=self.start_minut_int).grid(row=1,column=3)
        tk.Entry(root, textvariable=self.slut_time_int).grid(row=2,column=3)
        tk.Entry(root, textvariable=self.slut_minut_int).grid(row=3,column=3)

        # A button for user to submit work data.
        tk.Button(root, text="Submit", command=self.main).grid(row=4,column=0,columnspan=10)

        # Output area where the user receives feedback base on user input.
        self.output_area = tk.Text(root,height=15, width=43)
        self.output_area.grid(row=5, column=0, columnspan=10)

    def display_output(self,str): # This function is responsible for displaying any message to the output area.
        content = [str]
        self.output_area.delete(1.0, tk.END)
        for line in content:
            self.output_area.insert(tk.END, line)

    def valid_int_input(self,value): # This function validates if entry input is a number and returns it, or None if it's not a number.
        try:
            x = value.get()
            return x
        except:
            return None

    def valid_hour_nr(self,value): # This function validates whether the hour entry input is within range and returns it, or None if it's side of range.
        if value <0 or value >23:
            return None
        else:
            return value
        
    def valid_minute_nr(self,value): # This function validates whether the minute entry input is within range and returns it, or None if it's side of range.
        if value <0 or value >59:
            return None
        else:
            return value

    def calc_work_hour(self,start_time,start_minut,slut_time,slut_minut): # This function calculates the time the user has spend working according to input values.
        abstimer = slut_time - start_time
        absminut = slut_minut - start_minut

        if abstimer < 0:
            abstimer = abstimer + 24

        if absminut < 0:
            abstimer = abstimer - 1
            absminut = absminut + 60

        return (abstimer,absminut)

    def main(self): # This is the main function where the operation logics resides.
        # input are being verified and return ether as the original number or as None.
        start_time = self.valid_int_input(self.start_time_int)
        start_minut = self.valid_int_input(self.start_minut_int)
        slut_time = self.valid_int_input(self.slut_time_int)
        slut_minut = self.valid_int_input(self.slut_minut_int)

        # if input is not a number and returns as None user will be prompted to correct.
        if start_time == None or start_minut == None or slut_time == None or slut_minut == None:
            output_text = "Angiv venligt kun tal"
            self.display_output(output_text)
            
        else:
            # input is verified to be with in specified range and return ether as the original number or as None.
            start_time = self.valid_hour_nr(start_time)
            start_minut = self.valid_minute_nr(start_minut)
            slut_time = self.valid_hour_nr(slut_time)
            slut_minut = self.valid_minute_nr(slut_minut)

            # if hour input is out of range and returns as None user will be prompted to correct.
            if start_time == None or slut_time == None:
                output_text = "Ugyldigt tal, angiv et time tal imellem 00 og 23"
                self.display_output(output_text)

            # if minute input is out of range and returns as None user will be prompted to correct.
            elif start_minut == None or slut_minut == None:
                output_text = "Ugyldigt tal, angiv et minut tal imellem 00 og 59"
                self.display_output(output_text)
            else:
                # If all input are verified to be correct the amount of work hours are calculated and outputted to the user.
                abstimer,absminut = self.calc_work_hour(start_time,start_minut,slut_time,slut_minut)
                output_text = f'Du har arbejdet I {abstimer} timer og {absminut} minutter. Godt gået.'
                self.display_output(output_text)


if __name__ == "__main__":
    run = app(root)
    root.mainloop()
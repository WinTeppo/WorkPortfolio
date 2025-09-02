' Name: John Godwin Tejuco
' Section: BSCS 1-3
' Lab Midterm Exam In DCIT 23

Public Class Form1
    Private Sub btnCalculate_Click(sender As Object, e As EventArgs) Handles btnCalculate.Click
        'For Calculation and Error
        If Not Char.IsNumber(txtFirstNumber.Text) Then
            MessageBox.Show("Both Numbers must be integers")
        ElseIf Char.IsNumber(txtFirstNumber.Text) AndAlso Not Char.IsNumber(txtSecondNumber.Text) Then
            MessageBox.Show("Both Numbers must be integers")
        ElseIf Char.IsNumber(txtFirstNumber.Text) AndAlso Char.IsNumber(txtSecondNumber.Text) Then
            txtAnswer.Text = Val(txtFirstNumber.Text) + Val(txtSecondNumber.Text)
        End If
    End Sub
End Class

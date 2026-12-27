import { demo } from '../src/index'

test('both stores increment once', () => {
  const result = demo()
  expect(result.global).toBe(1)
  expect(result.component).toBe(1)
})
